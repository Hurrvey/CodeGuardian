# CodeGuardian 企业级智能代码审查与研发质量治理 Agent 实施计划书

## 1. 项目定位

**CodeGuardian** 是一个面向研发团队、架构团队、DevOps 团队的企业级智能代码审查与研发质量治理系统。

它在开发者提交 Pull Request 或 Merge Request 后，自动完成：

代码变更理解、影响范围分析、上下文检索、缺陷检测、安全风险识别、测试建议生成、结构化 Review 评论、质量报告沉淀、AgentOps 评测与审计追踪。

系统核心价值不是“泛泛地帮忙看代码”，而是构建一条 **可解释、可追溯、可验证、可治理** 的智能 Review 链路。

---

## 2. 首版目标

建议第一阶段先做一个 **Docker 可启动的企业级 Demo/MVP**，具备真实产品骨架、完整业务闭环和可扩展 Agent 架构。

首版必须完成：

1. 前端审查驾驶舱
2. GitHub/GitLab PR/MR Webhook 接入
3. PR Diff 拉取与解析
4. 多 Agent 审查工作流编排
5. RAG 上下文检索基础能力
6. 缺陷、安全、测试建议分析
7. 结构化 Review 评论生成
8. Review 评论回写 Git 平台
9. 质量报告入库
10. AgentOps 审计与评测数据记录
11. Docker Compose 一键启动

---

## 3. 推荐技术架构

### 3.1 总体架构

```text
GitHub / GitLab
      |
      | Webhook: PR Opened / Updated
      v
Backend API Gateway
      |
      v
Review Orchestrator
      |
      +--> PlannerAgent
      +--> CodeContextAgent
      +--> DiffAnalyzerAgent
      +--> BugHunterAgent
      +--> SecurityAgent
      +--> TestAgent
      +--> ReviewerAgent
      |
      v
Review Result / Quality Report
      |
      +--> GitHub / GitLab 评论回写
      +--> PostgreSQL 审查记录
      +--> Qdrant 向量上下文
      +--> AgentOps 审计日志
      +--> Frontend Dashboard
```

---

## 4. 技术选型

### 4.1 前端

建议使用：

```text
React + TypeScript + Vite + Tailwind CSS + shadcn/ui + Recharts
```

原因：

前端需要复刻你提供的高级驾驶舱风格，包括玻璃拟态卡片、多 Agent 工作流、风险矩阵、结构化评论列表、指标卡片和审计日志。React + Tailwind 最适合快速还原 `codeguardian_ui.html` 的视觉效果。

### 4.2 后端

建议使用：

```text
Python 3.11 + FastAPI + SQLAlchemy + Pydantic + Celery/RQ
```

原因：

Agent 编排、LLM 调用、RAG、静态分析工具整合都更适合 Python 生态。

### 4.3 Agent 编排

MVP 阶段可以先用自研轻量 Orchestrator，不必一开始引入过重框架。

后续可升级为：

```text
LangGraph / CrewAI / AutoGen
```

推荐第一版：

```text
自研 workflow engine + Agent Base Class
```

这样 Claude 更容易落地代码，工程结构也更清晰。

### 4.4 数据库与中间件

```text
PostgreSQL：存储 PR、审查任务、评论、质量报告、审计日志
Redis：异步任务队列与状态缓存
Qdrant：代码、文档、历史 Bug、规范文档向量检索
MinIO：可选，用于存储报告、扫描产物、归档文件
```

### 4.5 模型接入

设计为可插拔：

```text
OpenAI / Claude / Azure OpenAI / 私有大模型 / Ollama
```

通过统一接口：

```python
LLMProvider
```

避免后期被某个模型供应商锁死。

---

## 5. 系统模块设计

## 5.1 前端模块

建议页面：

```text
/frontend
  /src
    /pages
      DashboardPage.tsx
      PullRequestQueuePage.tsx
      ReviewDetailPage.tsx
      AgentWorkflowPage.tsx
      RuleCenterPage.tsx
      AgentOpsPage.tsx
      AuditLogPage.tsx
      TeamPolicyPage.tsx
    /components
      Sidebar.tsx
      Topbar.tsx
      HeroReviewCard.tsx
      AgentWorkflowCard.tsx
      KpiCards.tsx
      RiskAnnotatedDiff.tsx
      ReviewFindingsPanel.tsx
      RiskHeatmap.tsx
      AgentOpsPanel.tsx
      AuditPanel.tsx
    /api
      client.ts
      reviews.ts
      agents.ts
      policies.ts
    /types
      review.ts
      agent.ts
      policy.ts
```

首版重点复刻上传 UI 中这些区域：

```text
审查驾驶舱
PR 队列
多 Agent 工作流
规则与质量门禁
AgentOps 评测
安全与权限
审计日志
团队策略配置
```

视觉风格：

```text
浅色科技感背景
玻璃拟态卡片
蓝紫渐变主视觉
风险等级颜色：High 红色，Medium 橙色，Low 蓝色
代码 Diff 黑色面板
行级风险标记
质量门禁分数
Agent 执行状态标签
```

---

## 5.2 后端模块

```text
/backend
  /app
    /api
      routes_webhooks.py
      routes_reviews.py
      routes_reports.py
      routes_agents.py
      routes_policies.py
      routes_audit.py
    /core
      config.py
      database.py
      security.py
      logging.py
    /models
      pr.py
      review_task.py
      review_comment.py
      quality_report.py
      agent_trace.py
      audit_log.py
      policy.py
    /schemas
      pr.py
      review.py
      agent.py
      report.py
      policy.py
    /services
      git_provider.py
      github_service.py
      gitlab_service.py
      diff_service.py
      rag_service.py
      rule_service.py
      scanner_service.py
      report_service.py
      comment_writer.py
    /agents
      base.py
      planner_agent.py
      code_context_agent.py
      diff_analyzer_agent.py
      bug_hunter_agent.py
      security_agent.py
      test_agent.py
      reviewer_agent.py
      orchestrator.py
    /llm
      provider.py
      openai_provider.py
      claude_provider.py
      local_provider.py
    /workers
      review_worker.py
    main.py
```

---

# 6. 多 Agent 工作流设计

## 6.1 PlannerAgent

职责：

将 PR 审查任务拆解为标准执行链路。

输入：

```json
{
  "repo": "payment-service",
  "pr_number": 4287,
  "title": "Update payment confirmation logic",
  "changed_files": ["PaymentOrderService.java"]
}
```

输出：

```json
{
  "steps": [
    "generate_change_summary",
    "identify_impact_files",
    "retrieve_context",
    "match_rules",
    "analyze_defects",
    "scan_security",
    "evaluate_tests",
    "generate_review_comments",
    "generate_quality_report"
  ],
  "risk_focus": [
    "payment_amount_calculation",
    "order_status_transition",
    "permission_check",
    "transaction_consistency",
    "pii_logging"
  ]
}
```

---

## 6.2 CodeContextAgent

职责：

基于 RAG 检索本次 Review 所需上下文。

检索来源：

```text
相关代码文件
接口定义
架构设计文档
代码规范文档
历史 Bug
线上事故复盘
同类模块实现
团队 Review 规则
SonarQube 扫描结果
SAST/DAST 结果
依赖漏洞库
```

输出必须包含：

```json
{
  "contexts": [
    {
      "type": "architecture_doc",
      "title": "Payment Service Architecture",
      "snippet": "...",
      "source": "docs/payment-architecture.md",
      "relevance_score": 0.91
    }
  ]
}
```

---

## 6.3 DiffAnalyzerAgent

职责：

分析 PR 中新增、删除、修改代码。

重点识别：

```text
核心逻辑变化
边界条件变化
异常处理变化
事务边界变化
接口兼容性影响
数据结构变化
权限判断变化
日志输出变化
```

输出：

```json
{
  "change_summary": "本次变更调整了支付确认流程，在扣款前应用优惠券金额，并新增支付结果返回。",
  "critical_lines": [
    {
      "file": "PaymentOrderService.java",
      "line": 184,
      "reason": "支付调用前缺少权限和订单状态二次校验"
    }
  ],
  "impact_scope": [
    "payment confirmation",
    "order status transition",
    "audit logging",
    "refund flow"
  ]
}
```

---

## 6.4 BugHunterAgent

职责：

发现潜在缺陷。

检测方向：

```text
空指针
并发问题
事务遗漏
资源泄漏
数据一致性风险
异常分支缺失
幂等性缺失
边界条件遗漏
状态机非法流转
```

输出示例：

```json
{
  "issues": [
    {
      "category": "transaction_consistency",
      "severity": "high",
      "confidence": 0.88,
      "file": "PaymentOrderService.java",
      "line": 188,
      "title": "支付成功与订单落库不在同一事务边界内",
      "reason": "外部扣款成功但 repository.save 失败时，可能导致资金状态和订单状态不一致。",
      "suggestion": "引入事务补偿、幂等事件或支付状态回查机制。",
      "verification": "模拟 paymentClient.charge 成功但 repository.save 抛异常的场景。"
    }
  ]
}
```

---

## 6.5 SecurityAgent

职责：

识别安全风险。

检测方向：

```text
SQL 注入
越权访问
敏感信息泄露
依赖漏洞
硬编码密钥
不安全反序列化
接口鉴权缺失
日志 PII 泄露
路径遍历
SSRF
XSS
CSRF
```

输出示例：

```json
{
  "security_findings": [
    {
      "category": "authorization",
      "severity": "high",
      "confidence": 0.91,
      "file": "PaymentOrderService.java",
      "line": 184,
      "title": "支付接口调用前缺少权限校验",
      "evidence": [
        "命中规则 SEC-AUTH-07",
        "高风险支付链路",
        "历史事故 INC-219"
      ],
      "fix": "在调用 paymentClient.charge 前校验用户角色、订单归属和订单状态。",
      "test_cases": [
        "非订单所有者尝试支付",
        "已支付订单重复支付",
        "管理员和普通用户权限差异"
      ]
    }
  ]
}
```

---

## 6.6 TestAgent

职责：

根据变更自动生成测试建议。

输出类型：

```text
单元测试
接口测试
回归测试
异常测试
边界测试
安全测试
性能/并发测试
```

输出示例：

```json
{
  "test_suggestions": [
    {
      "type": "unit",
      "name": "should_reject_duplicate_payment",
      "target": "PaymentOrderService.confirm",
      "description": "当订单状态已为 PAID 时，应拒绝重复扣款。",
      "priority": "high"
    }
  ]
}
```

---

## 6.7 ReviewerAgent

职责：

将所有 Agent 结果整合成结构化 Review 评论，并回写 Git 平台。

评论格式必须包含：

```text
问题标题
风险等级
分类：必须修复 / 建议优化 / 需要人工确认
代码位置
风险原因
影响范围
命中规则
历史依据
修复建议
验证方式
置信度
```

示例 Markdown：

```markdown
### [必须修复 · High] 支付接口调用前缺少权限与订单状态二次校验

**位置**：PaymentOrderService.java:L184  
**置信度**：91%  
**命中规则**：SEC-AUTH-07  
**风险原因**：当前逻辑在调用 `paymentClient.charge` 前未确认用户角色、订单归属和订单状态，可能导致越权支付或重复支付。  
**影响范围**：支付确认、订单状态流转、退款链路、财务对账。  
**修复建议**：在扣款前补充用户权限、订单归属、订单状态和幂等键校验。  
**验证方式**：
1. 非订单所有者支付应失败。
2. 已支付订单重复支付应失败。
3. 支付成功但订单保存失败应触发补偿流程。
```

---

# 7. 数据模型设计

## 7.1 PullRequest

```sql
id
provider
repo_owner
repo_name
pr_number
title
author
source_branch
target_branch
status
created_at
updated_at
```

## 7.2 ReviewTask

```sql
id
pull_request_id
status
quality_score
risk_level
started_at
finished_at
error_message
```

## 7.3 ReviewComment

```sql
id
review_task_id
file_path
line_number
severity
category
confidence
title
body
suggestion
verification
classification
git_comment_id
created_at
```

## 7.4 AgentTrace

```sql
id
review_task_id
agent_name
input_summary
output_summary
tool_calls
latency_ms
tokens_used
status
created_at
```

## 7.5 QualityReport

```sql
id
review_task_id
summary
risk_count_high
risk_count_medium
risk_count_low
must_fix_count
suggestion_count
manual_confirm_count
test_suggestion_count
quality_gate_status
created_at
```

## 7.6 AuditLog

```sql
id
actor
action
resource_type
resource_id
repo
file_path
metadata
created_at
```

---

# 8. API 设计

## 8.1 Webhook 接口

```http
POST /api/webhooks/github
POST /api/webhooks/gitlab
```

用途：

接收 PR/MR 创建、更新、重新打开事件。

---

## 8.2 Review 接口

```http
GET /api/reviews
GET /api/reviews/{review_id}
POST /api/reviews/{review_id}/rerun
POST /api/reviews/{review_id}/approve-comments
POST /api/reviews/{review_id}/writeback
```

---

## 8.3 Agent 接口

```http
GET /api/reviews/{review_id}/agents
GET /api/reviews/{review_id}/traces
```

---

## 8.4 报告接口

```http
GET /api/reports/{review_id}
GET /api/reports/{review_id}/export
```

---

## 8.5 策略接口

```http
GET /api/policies
POST /api/policies
PUT /api/policies/{policy_id}
DELETE /api/policies/{policy_id}
```

---

# 9. Docker 启动设计

## 9.1 docker-compose.yml

建议包含：

```yaml
services:
  frontend:
    build: ./frontend
    ports:
      - "3000:3000"
    environment:
      - VITE_API_BASE_URL=http://localhost:8000
    depends_on:
      - backend

  backend:
    build: ./backend
    ports:
      - "8000:8000"
    env_file:
      - .env
    depends_on:
      - postgres
      - redis
      - qdrant

  worker:
    build: ./backend
    command: celery -A app.workers.review_worker worker --loglevel=info
    env_file:
      - .env
    depends_on:
      - backend
      - redis
      - postgres
      - qdrant

  postgres:
    image: postgres:16
    environment:
      POSTGRES_DB: codeguardian
      POSTGRES_USER: codeguardian
      POSTGRES_PASSWORD: codeguardian
    ports:
      - "5432:5432"
    volumes:
      - postgres_data:/var/lib/postgresql/data

  redis:
    image: redis:7
    ports:
      - "6379:6379"

  qdrant:
    image: qdrant/qdrant:latest
    ports:
      - "6333:6333"
    volumes:
      - qdrant_data:/qdrant/storage

volumes:
  postgres_data:
  qdrant_data:
```

---

## 9.2 .env.example

```env
APP_ENV=development
DATABASE_URL=postgresql+psycopg2://codeguardian:codeguardian@postgres:5432/codeguardian
REDIS_URL=redis://redis:6379/0
QDRANT_URL=http://qdrant:6333

LLM_PROVIDER=mock
OPENAI_API_KEY=
ANTHROPIC_API_KEY=

GITHUB_APP_ID=
GITHUB_PRIVATE_KEY=
GITHUB_WEBHOOK_SECRET=
GITHUB_TOKEN=

GITLAB_TOKEN=
GITLAB_WEBHOOK_SECRET=

ENABLE_GIT_WRITEBACK=false
ENABLE_MOCK_REVIEW=true
```

MVP 建议默认：

```text
LLM_PROVIDER=mock
ENABLE_MOCK_REVIEW=true
```

这样 Claude 可以先实现完整系统闭环，不依赖真实模型 Key。

---

# 10. MVP 开发阶段规划

## 阶段 1：项目骨架与 Docker 启动

目标：

跑通前端、后端、数据库、Redis、Qdrant。

交付物：

```text
frontend Dockerfile
backend Dockerfile
docker-compose.yml
.env.example
README.md
FastAPI health check
React Dashboard 首页
```

验收标准：

```bash
docker compose up --build
```

启动后可访问：

```text
http://localhost:3000
http://localhost:8000/docs
```

---

## 阶段 2：前端 UI 复刻

目标：

参考 `codeguardian_ui.html` 实现 React 版本驾驶舱。

页面包括：

```text
侧边栏
顶部搜索栏
PR 审查 Hero 卡片
质量门禁卡片
多 Agent 工作流卡片
KPI 卡片
风险标注 Diff 面板
结构化 Review 评论
风险热点矩阵
AgentOps 面板
审计合规面板
```

验收标准：

前端页面视觉上接近上传的 HTML，布局稳定，数据先使用 Mock API。

---

## 阶段 3：PR/MR 数据模型与 Mock Review

目标：

先不接真实 Git 平台，构建内部 Review 数据闭环。

实现：

```text
POST /api/mock/reviews
GET /api/reviews
GET /api/reviews/{id}
GET /api/reviews/{id}/agents
GET /api/reports/{id}
```

内置一个 payment-service 示例 PR。

验收标准：

前端可以展示 Mock PR 的完整审查流程和结果。

---

## 阶段 4：Agent Orchestrator

目标：

实现多 Agent 执行链路。

代码结构：

```python
class BaseAgent:
    name: str

    async def run(self, context: ReviewContext) -> AgentResult:
        raise NotImplementedError
```

Orchestrator 顺序：

```text
PlannerAgent
CodeContextAgent
DiffAnalyzerAgent
BugHunterAgent
SecurityAgent
TestAgent
ReviewerAgent
```

验收标准：

一次 Review 执行后，数据库中有：

```text
ReviewTask
AgentTrace
ReviewComment
QualityReport
AuditLog
```

---

## 阶段 5：GitHub/GitLab 接入

目标：

实现真实 PR/MR 拉取。

GitHub：

```text
获取 PR metadata
获取 changed files
获取 diff patch
获取 file content
创建 review comment
```

GitLab：

```text
获取 MR metadata
获取 diff
获取 file content
创建 discussion/comment
```

验收标准：

配置 Token 后，可以对真实测试仓库提交 PR 并生成审查结果。

---

## 阶段 6：RAG 上下文检索

目标：

实现代码、规范、架构文档、历史 Bug 的向量化检索。

首版支持：

```text
上传 Markdown 文档
上传代码规范
上传事故复盘
索引仓库文件片段
按 PR diff 检索相关上下文
```

验收标准：

CodeContextAgent 输出关联上下文，并在 ReviewComment 中带上 evidence。

---

## 阶段 7：静态扫描与安全工具集成

目标：

接入基础扫描能力。

建议先接：

```text
Semgrep
Bandit
npm audit
pip-audit
gitleaks
SonarQube API 可选
```

验收标准：

SecurityAgent 能合并静态扫描结果和 LLM 推理结果。

---

## 阶段 8：AgentOps 与评测闭环

目标：

记录和评估 Agent 效果。

指标包括：

```text
缺陷识别准确率
安全问题召回率
误报率
Review 建议采纳率
测试建议有效性
评论回写成功率
平均审查耗时
高风险问题命中率
```

验收标准：

AgentOps 页面可以展示：

```text
建议采纳率
误报率
上下文命中率
缺陷复发率
模型调用成本
Agent 执行耗时
```

---

# 11. 质量门禁设计

## 11.1 评分维度

```text
缺陷风险：30%
安全风险：30%
测试覆盖：20%
架构一致性：10%
代码规范：10%
```

## 11.2 质量门禁状态

```text
Pass：无 High 风险，质量分 >= 85
Conditional Pass：存在 Medium 风险，质量分 >= 70
Fail：存在必须修复 High 风险，或质量分 < 70
Manual Review Required：涉及支付、风控、隐私、核心权限模块
```

## 11.3 评论分类

```text
必须修复
建议优化
需要人工确认
```

---

# 12. 权限与安全设计

必须实现：

```text
仓库级访问控制
用户级权限校验
Webhook 签名校验
Git Token 加密存储
源码不长期持久化
日志脱敏
审计日志
高风险模块人工复核
```

高风险模块默认规则：

```text
payment
risk
auth
permission
privacy
user-profile
order
settlement
refund
invoice
```

命中后：

```text
提高审查严格度
提高风险权重
禁止自动合并
要求人工复核
输出更详细验证建议
```

---

# 13. 给 Claude 的落地开发指令

可以直接把下面这段交给 Claude Code 使用：

```text
请为 CodeGuardian 创建一个可 Docker 启动的全栈项目。

技术栈：
- Frontend: React + TypeScript + Vite + Tailwind CSS
- Backend: Python 3.11 + FastAPI + SQLAlchemy + Pydantic
- DB: PostgreSQL
- Queue: Redis
- Vector DB: Qdrant
- Container: Docker Compose

请实现以下内容：

1. 创建 monorepo 结构：
   /frontend
   /backend
   /docs
   /deploy
   docker-compose.yml
   .env.example
   README.md

2. 前端实现一个 CodeGuardian 审查驾驶舱页面，视觉参考 codeguardian_ui.html：
   - Sidebar
   - Topbar
   - Hero Review Card
   - Quality Gate
   - Multi-Agent Workflow
   - KPI Cards
   - Risk Annotated Diff
   - Structured Review Findings
   - Risk Heatmap
   - AgentOps Panel
   - Audit Compliance Panel

3. 后端实现 FastAPI：
   - GET /health
   - GET /api/reviews
   - GET /api/reviews/{review_id}
   - POST /api/mock/reviews
   - GET /api/reviews/{review_id}/agents
   - GET /api/reports/{review_id}
   - POST /api/reviews/{review_id}/rerun

4. 实现多 Agent 架构：
   - BaseAgent
   - PlannerAgent
   - CodeContextAgent
   - DiffAnalyzerAgent
   - BugHunterAgent
   - SecurityAgent
   - TestAgent
   - ReviewerAgent
   - ReviewOrchestrator

5. MVP 阶段先使用 MockLLMProvider，返回稳定的示例审查结果，示例场景为 payment-service 的支付确认逻辑变更。

6. 所有 ReviewComment 必须包含：
   - file_path
   - line_number
   - severity
   - confidence
   - classification
   - title
   - reason
   - suggestion
   - evidence
   - verification

7. 使用 PostgreSQL 存储：
   - PullRequest
   - ReviewTask
   - ReviewComment
   - AgentTrace
   - QualityReport
   - AuditLog

8. 使用 Docker Compose 一键启动：
   docker compose up --build

9. README 中写清楚：
   - 如何启动
   - 如何访问前端
   - 如何访问 FastAPI docs
   - 如何创建 Mock Review
   - 后续如何配置 GitHub/GitLab Token

请优先保证项目能完整跑起来，其次再完善真实 GitHub/GitLab 接入。
```

---

# 14. 建议的目录结构

```text
codeguardian/
  docker-compose.yml
  .env.example
  README.md

  frontend/
    Dockerfile
    package.json
    vite.config.ts
    tailwind.config.js
    src/
      main.tsx
      App.tsx
      api/
      components/
      pages/
      types/

  backend/
    Dockerfile
    requirements.txt
    alembic.ini
    app/
      main.py
      core/
      api/
      models/
      schemas/
      services/
      agents/
      llm/
      workers/
      db/
    migrations/

  docs/
    architecture.md
    agent-workflow.md
    api.md
    security.md
    evaluation.md

  deploy/
    nginx.conf
```

---

# 15. 首版 Mock Review 示例

建议首版内置一个样例 PR：

```text
Repo: payment-service
PR: #4287
Title: 订单状态流转与支付金额计算变更
File: PaymentOrderService.java
```

模拟问题：

```text
L184：支付接口调用前缺少权限与订单状态二次校验
L188：支付成功与订单落库不在同一事务边界内
L186：审计日志包含未脱敏手机号
Tests：缺少优惠券边界金额、重复回调、部分退款回归测试
```

这正好与 UI 中展示的样例一致，方便 Claude 快速完成前后端联调。

---

# 16. README 启动说明应包含

```bash
cp .env.example .env
docker compose up --build
```

访问：

```text
Frontend: http://localhost:3000
Backend API: http://localhost:8000
Swagger Docs: http://localhost:8000/docs
Qdrant: http://localhost:6333/dashboard
```

创建 Mock Review：

```bash
curl -X POST http://localhost:8000/api/mock/reviews
```

查看 Review：

```bash
curl http://localhost:8000/api/reviews
```

---

# 17. 验收清单

## MVP 验收

```text
[ ] Docker Compose 可一键启动
[ ] 前端页面能正常访问
[ ] UI 风格接近 codeguardian_ui.html
[ ] 后端 Swagger 可访问
[ ] 可以创建 Mock Review
[ ] 前端能展示 Review 详情
[ ] 多 Agent 工作流有执行状态
[ ] Review 评论包含行号、风险等级、置信度、证据和验证方式
[ ] Quality Gate 能显示 Pass / Conditional Pass / Fail
[ ] AgentOps 页面能展示基础指标
[ ] 审计日志能记录 Agent 执行链路
```

## 企业版验收

```text
[ ] GitHub PR Webhook 可用
[ ] GitLab MR Webhook 可用
[ ] 可拉取真实 Diff
[ ] 可回写真实 Review 评论
[ ] 可接入团队规范文档
[ ] 可检索历史 Bug 与事故复盘
[ ] 可接入 Semgrep / Gitleaks / SonarQube
[ ] 高风险模块触发人工复核
[ ] Token 与源码访问符合权限控制
[ ] AgentOps 可评估误报率、采纳率、安全召回率
```

---

# 18. 开发优先级建议

第一优先级：

```text
Docker 启动
前端驾驶舱
Mock Review
Agent Orchestrator
结构化评论
质量报告
```

第二优先级：

```text
GitHub/GitLab 接入
评论回写
RAG 检索
规则中心
审计日志
```

第三优先级：

```text
SAST/DAST 集成
SonarQube 集成
AgentOps 离线评测集
团队级策略配置
权限与安全增强
```

---

# 19. 最终交付形态

最终项目应该是：

```text
一个可 Docker Compose 启动的 CodeGuardian 全栈系统。
```

启动后，用户可以：

```text
1. 打开审查驾驶舱。
2. 查看 PR 审查队列。
3. 点击某个 PR 进入 Review 详情。
4. 查看多 Agent 执行链路。
5. 查看代码行级风险标注。
6. 查看结构化 Review 评论。
7. 查看质量门禁结果。
8. 查看 AgentOps 指标。
9. 查看审计日志。
10. 后续接入 GitHub/GitLab 后，自动回写评论。
```

建议实现 **Mock 可运行版本**，再逐步接入真实 Git 平台和真实模型。这样项目不会卡在 Token、权限、Webhook、模型 Key 或外部服务配置上，能最快拿到一个完整可演示、可扩展、可迭代的 CodeGuardian。
