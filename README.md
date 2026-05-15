# CodeGuardian

**企业级智能代码审查与研发质量治理 Agent 系统**

CodeGuardian 在开发者提交 PR/MR 后，自动完成代码变更理解、影响范围分析、缺陷检测、安全风险识别、测试建议生成、结构化 Review 评论生成和质量报告。

---

## 🚀 快速启动

### 1. 配置环境变量

```bash
cp .env.example .env
```

### 2. Docker Compose 一键启动

```bash
docker compose up --build
```

### 3. 访问服务

| 服务 | 地址 |
|------|------|
| 前端驾驶舱 | http://localhost:3333 |
| 后端 API | http://localhost:5555 |
| Swagger 文档 | http://localhost:5555/docs |
| Qdrant 向量库 | http://localhost:6333/dashboard |

### 4. 创建 Mock Review

```bash
curl -X POST http://localhost:5555/api/mock/reviews
```

或在前端页面点击「创建 Mock Review」按钮。

### 5. 查看 Review 列表

```bash
curl http://localhost:5555/api/reviews
```

---

## 📋 技术栈

| 层级 | 技术 |
|------|------|
| 前端 | React 18 + TypeScript + Vite + Tailwind CSS 4 + Recharts |
| 后端 | Python 3.11 + FastAPI + SQLAlchemy 2.0 + Pydantic V2 |
| 数据库 | PostgreSQL 16 |
| 队列 | Redis 7 |
| 向量库 | Qdrant |
| 容器化 | Docker Compose |

---

## 🏗️ 项目结构

```
codeguardian/
├── docker-compose.yml
├── .env.example
├── README.md
├── frontend/              # React 前端
│   ├── src/
│   │   ├── components/    # UI 组件
│   │   ├── api/           # API 客户端
│   │   ├── types/         # TypeScript 类型
│   │   └── App.tsx        # 主应用
│   └── Dockerfile
├── backend/               # FastAPI 后端
│   ├── app/
│   │   ├── api/           # API 路由
│   │   ├── agents/        # 多 Agent 系统
│   │   ├── models/        # 数据库模型
│   │   ├── schemas/       # Pydantic 模式
│   │   ├── llm/           # LLM 提供商
│   │   └── main.py        # 应用入口
│   └── Dockerfile
└── docs/                  # 文档
```

---

## 🤖 多 Agent 工作流

| Agent | 职责 |
|-------|------|
| PlannerAgent | 审查任务拆解与风险识别 |
| CodeContextAgent | RAG 上下文检索 |
| DiffAnalyzerAgent | 代码 Diff 分析 |
| BugHunterAgent | 潜在缺陷检测 |
| SecurityAgent | 安全风险识别 |
| TestAgent | 测试建议生成 |
| ReviewerAgent | 结构化评论整合 |

---

## 🔧 配置 GitHub/GitLab Token

编辑 `.env` 文件：

```env
# GitHub
GITHUB_TOKEN=ghp_xxxxxxxxxxxx
GITHUB_WEBHOOK_SECRET=your-webhook-secret

# GitLab
GITLAB_TOKEN=glpat-xxxxxxxxxxxx
GITLAB_WEBHOOK_SECRET=your-webhook-secret

# 启用真实模型
LLM_PROVIDER=openai
OPENAI_API_KEY=sk-xxxxxxxxxxxx
```

---

## 📝 API 文档

启动后访问 http://localhost:5555/docs 查看完整的 Swagger API 文档。

主要接口：

- `POST /api/mock/reviews` - 创建 Mock Review
- `GET /api/reviews` - 审查列表
- `GET /api/reviews/{id}` - 审查详情
- `GET /api/reviews/{id}/agents` - Agent 执行链路
- `GET /api/reports/{id}` - 质量报告
- `GET /api/audit-logs` - 审计日志
- `POST /api/webhooks/github` - GitHub Webhook
- `POST /api/webhooks/gitlab` - GitLab Webhook

---

## 📜 License

MIT
