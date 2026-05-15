"""Reports API routes"""

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from app.core.database import get_db
from app.models.quality_report import QualityReport
from app.models.review_comment import ReviewComment

router = APIRouter()


@router.get("/reports/{review_id}")
async def get_report(review_id: int, db: AsyncSession = Depends(get_db)):
    """Get quality report for a review."""
    result = await db.execute(
        select(QualityReport).where(QualityReport.review_task_id == review_id)
    )
    report = result.scalar_one_or_none()

    if not report:
        raise HTTPException(status_code=404, detail="Report not found")

    # Get test suggestions from ReviewerAgent output (stored in comments)
    comments_result = await db.execute(
        select(ReviewComment).where(ReviewComment.review_task_id == review_id)
    )
    comments = comments_result.scalars().all()

    return {
        "report": {
            "id": report.id,
            "review_task_id": report.review_task_id,
            "summary": report.summary,
            "quality_score": report.quality_score,
            "quality_gate_status": report.quality_gate_status,
            "risk_count_high": report.risk_count_high,
            "risk_count_medium": report.risk_count_medium,
            "risk_count_low": report.risk_count_low,
            "must_fix_count": report.must_fix_count,
            "suggestion_count": report.suggestion_count,
            "manual_confirm_count": report.manual_confirm_count,
            "test_suggestion_count": report.test_suggestion_count,
            "scores": {
                "defect": report.defect_score,
                "security": report.security_score,
                "test": report.test_score,
                "architecture": report.architecture_score,
                "convention": report.convention_score,
            },
        },
        "comments_summary": {
            "total": len(comments),
            "by_severity": {
                "high": sum(1 for c in comments if c.severity == "high"),
                "medium": sum(1 for c in comments if c.severity == "medium"),
                "low": sum(1 for c in comments if c.severity == "low"),
            },
            "by_classification": {
                "must_fix": sum(1 for c in comments if c.classification == "must_fix"),
                "suggestion": sum(1 for c in comments if c.classification == "suggestion"),
                "manual_confirm": sum(1 for c in comments if c.classification == "manual_confirm"),
            },
        },
    }
