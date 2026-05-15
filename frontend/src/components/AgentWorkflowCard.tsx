import { CheckCircle, Clock, AlertCircle, Bot } from 'lucide-react'
import type { AgentTrace } from '../types/review'

interface Props {
  traces: AgentTrace[]
}

const agentIcons: Record<string, string> = {
  PlannerAgent: '📋',
  CodeContextAgent: '🔍',
  DiffAnalyzerAgent: '📊',
  BugHunterAgent: '🐛',
  SecurityAgent: '🔒',
  TestAgent: '🧪',
  ReviewerAgent: '📝',
}

const agentLabels: Record<string, string> = {
  PlannerAgent: '任务规划',
  CodeContextAgent: 'RAG 上下文检索',
  DiffAnalyzerAgent: 'Diff 分析',
  BugHunterAgent: '缺陷检测',
  SecurityAgent: '安全风险识别',
  TestAgent: '测试建议生成',
  ReviewerAgent: '结构化评论生成',
}

export default function AgentWorkflowCard({ traces }: Props) {
  return (
    <div className="glass-card p-6 slide-up">
      <div className="flex items-center gap-2 mb-5">
        <Bot size={18} className="text-primary" />
        <h4 className="text-sm font-semibold text-slate-500 uppercase tracking-wider">多 Agent 工作流</h4>
        <span className="ml-auto text-xs text-slate-400">
          {traces.length} agents · {traces.reduce((s, t) => s + (t.latency_ms || 0), 0)}ms
        </span>
      </div>

      <div className="space-y-1">
        {traces.map((trace, i) => (
          <div key={trace.id} className="agent-step">
            {/* Status Icon */}
            <div className="absolute left-0 top-1.5">
              {trace.status === 'completed' ? (
                <CheckCircle size={22} className="text-success" />
              ) : trace.status === 'running' ? (
                <Clock size={22} className="text-warning animate-spin" />
              ) : (
                <AlertCircle size={22} className="text-danger" />
              )}
            </div>

            <div className="flex items-center justify-between py-2 px-3 rounded-lg hover:bg-slate-50/60 transition-colors">
              <div className="flex items-center gap-2">
                <span className="text-base">{agentIcons[trace.agent_name] || '🤖'}</span>
                <div>
                  <p className="text-sm font-medium text-slate-700">{trace.agent_name}</p>
                  <p className="text-[11px] text-slate-400">{agentLabels[trace.agent_name] || ''}</p>
                </div>
              </div>
              <div className="flex items-center gap-3">
                <span className="text-xs text-slate-400">{trace.latency_ms}ms</span>
                <span className="text-xs text-slate-400">{trace.tokens_used} tokens</span>
                <span className={`status-badge text-[10px] ${
                  trace.status === 'completed'
                    ? 'bg-success/10 text-success'
                    : trace.status === 'failed'
                    ? 'bg-danger/10 text-danger'
                    : 'bg-warning/10 text-warning'
                }`}>
                  {trace.status}
                </span>
              </div>
            </div>
          </div>
        ))}
      </div>
    </div>
  )
}
