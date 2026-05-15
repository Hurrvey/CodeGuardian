"""Reviews API routes"""

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, desc
from typing import List

from app.core.database import get_db
from app.models.pr import PullRequest
from app.models.review_task import ReviewTask
from app.models.review_comment import ReviewComment
from app.models.quality_report import QualityReport
from app.models.agent_trace import AgentTrace
from app.models.audit_log import AuditLog
from app.schemas.review import ReviewTaskResponse, ReviewDetailResponse, ReviewCommentResponse
from app.schemas.agent import ReviewContext
from app.agents.orchestrator import ReviewOrchestrator

router = APIRouter()


@router.get("/reviews", response_model=List[dict])
async def list_reviews(db: AsyncSession = Depends(get_db)):
    """List all review tasks with PR info."""
    result = await db.execute(
        select(ReviewTask, PullRequest)
        .join(PullRequest, ReviewTask.pull_request_id == PullRequest.id)
        .order_by(desc(ReviewTask.created_at))
    )
    rows = result.all()
    reviews = []
    for task, pr in rows:
        reviews.append({
            "id": task.id,
            "pr_number": pr.pr_number,
            "title": pr.title,
            "repo": f"{pr.repo_owner}/{pr.repo_name}",
            "author": pr.author,
            "status": task.status,
            "quality_score": task.quality_score,
            "risk_level": task.risk_level,
            "change_summary": task.change_summary,
            "created_at": task.created_at.isoformat() if task.created_at else None,
            "finished_at": task.finished_at.isoformat() if task.finished_at else None,
        })
    return reviews


@router.get("/reviews/{review_id}")
async def get_review(review_id: int, db: AsyncSession = Depends(get_db)):
    """Get detailed review information including comments and quality report."""
    task = await db.get(ReviewTask, review_id)
    if not task:
        raise HTTPException(status_code=404, detail="Review not found")

    pr = await db.get(PullRequest, task.pull_request_id)

    # Get comments
    comments_result = await db.execute(
        select(ReviewComment)
        .where(ReviewComment.review_task_id == review_id)
        .order_by(ReviewComment.severity.desc())
    )
    comments = comments_result.scalars().all()

    # Get quality report
    report_result = await db.execute(
        select(QualityReport).where(QualityReport.review_task_id == review_id)
    )
    report = report_result.scalar_one_or_none()

    # Get agent traces
    traces_result = await db.execute(
        select(AgentTrace)
        .where(AgentTrace.review_task_id == review_id)
        .order_by(AgentTrace.created_at)
    )
    traces = traces_result.scalars().all()

    return {
        "review": {
            "id": task.id,
            "pull_request_id": task.pull_request_id,
            "status": task.status,
            "quality_score": task.quality_score,
            "risk_level": task.risk_level,
            "change_summary": task.change_summary,
            "started_at": task.started_at.isoformat() if task.started_at else None,
            "finished_at": task.finished_at.isoformat() if task.finished_at else None,
            "created_at": task.created_at.isoformat() if task.created_at else None,
        },
        "pr": {
            "id": pr.id,
            "provider": pr.provider,
            "repo_owner": pr.repo_owner,
            "repo_name": pr.repo_name,
            "pr_number": pr.pr_number,
            "title": pr.title,
            "author": pr.author,
            "source_branch": pr.source_branch,
            "target_branch": pr.target_branch,
            "status": pr.status,
        } if pr else None,
        "comments": [
            {
                "id": c.id,
                "file_path": c.file_path,
                "line_number": c.line_number,
                "severity": c.severity,
                "category": c.category,
                "confidence": c.confidence,
                "title": c.title,
                "body": c.body,
                "suggestion": c.suggestion,
                "verification": c.verification,
                "evidence": c.evidence,
                "classification": c.classification,
                "rule_id": c.rule_id,
                "created_at": c.created_at.isoformat() if c.created_at else None,
            }
            for c in comments
        ],
        "quality_report": {
            "id": report.id,
            "summary": report.summary,
            "quality_score": report.quality_score,
            "risk_count_high": report.risk_count_high,
            "risk_count_medium": report.risk_count_medium,
            "risk_count_low": report.risk_count_low,
            "must_fix_count": report.must_fix_count,
            "suggestion_count": report.suggestion_count,
            "manual_confirm_count": report.manual_confirm_count,
            "test_suggestion_count": report.test_suggestion_count,
            "quality_gate_status": report.quality_gate_status,
            "defect_score": report.defect_score,
            "security_score": report.security_score,
            "test_score": report.test_score,
            "architecture_score": report.architecture_score,
            "convention_score": report.convention_score,
        } if report else None,
        "agent_traces": [
            {
                "id": t.id,
                "agent_name": t.agent_name,
                "status": t.status,
                "latency_ms": t.latency_ms,
                "tokens_used": t.tokens_used,
                "output_summary": t.output_summary,
                "created_at": t.created_at.isoformat() if t.created_at else None,
            }
            for t in traces
        ],
    }


@router.post("/reviews/{review_id}/rerun")
async def rerun_review(review_id: int, db: AsyncSession = Depends(get_db)):
    """Re-run a review."""
    task = await db.get(ReviewTask, review_id)
    if not task:
        raise HTTPException(status_code=404, detail="Review not found")

    pr = await db.get(PullRequest, task.pull_request_id)

    # Create new review task
    new_task = ReviewTask(pull_request_id=pr.id, status="pending")
    db.add(new_task)
    await db.flush()

    context = ReviewContext(
        review_task_id=new_task.id,
        pr_number=pr.pr_number,
        repo_owner=pr.repo_owner,
        repo_name=pr.repo_name,
        title=pr.title,
        author=pr.author,
        changed_files=["PaymentOrderService.java"],
    )

    orchestrator = ReviewOrchestrator()
    result = await orchestrator.run_review(context, db)
    return result


@router.post("/mock/reviews")
async def create_mock_review(db: AsyncSession = Depends(get_db)):
    """Create a mock review for the payment-service demo scenario."""
    # Create mock PR
    pr = PullRequest(
        provider="github",
        repo_owner="acme-corp",
        repo_name="payment-service",
        pr_number=4287,
        title="feat: 订单状态流转与支付金额计算变更",
        author="zhangsan",
        source_branch="feature/payment-confirm-v2",
        target_branch="main",
        status="open",
    )
    db.add(pr)
    await db.flush()

    # Create review task
    task = ReviewTask(pull_request_id=pr.id, status="pending")
    db.add(task)
    await db.flush()

    # Run the review pipeline
    context = ReviewContext(
        review_task_id=task.id,
        pr_number=pr.pr_number,
        repo_owner=pr.repo_owner,
        repo_name=pr.repo_name,
        title=pr.title,
        author=pr.author,
        changed_files=["PaymentOrderService.java"],
        diff_content=MOCK_DIFF,
    )

    orchestrator = ReviewOrchestrator()
    result = await orchestrator.run_review(context, db)

    return {
        "message": "Mock review created successfully",
        "review_id": task.id,
        "pr_number": pr.pr_number,
        **result,
    }


MOCK_DIFF = """
diff --git a/src/main/java/com/acme/payment/PaymentOrderService.java b/src/main/java/com/acme/payment/PaymentOrderService.java
index 3a5b7c2..f8d9e1a 100644
--- a/src/main/java/com/acme/payment/PaymentOrderService.java
+++ b/src/main/java/com/acme/payment/PaymentOrderService.java
@@ -170,6 +170,20 @@ public class PaymentOrderService {

     public PaymentResult confirmPayment(Long orderId, Long userId) {
         PaymentOrder order = repository.findById(orderId);
+
+        // Apply coupon discount
+        BigDecimal couponAmount = couponService.getApplicableCoupon(orderId);
+        BigDecimal finalAmount = order.getAmount().subtract(couponAmount);
+
+        // Process payment
+        PaymentResult result = paymentClient.charge(
+            order.getId(),
+            finalAmount,
+            order.getCurrency()
+        );
+
+        log.info("Payment processed for user: " + user.getPhone() + ", order: " + orderId);
+
+        order.setStatus(OrderStatus.PAID);
+        order.setPaidAmount(finalAmount);
+        repository.save(order);
+
+        return result;
     }
"""
