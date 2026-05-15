import { ScrollText, CheckCircle } from 'lucide-react'
import type { AgentTrace } from '../types/review'

interface Props {
  traces: AgentTrace[]
}

export default function AuditPanel({ traces }: Props) {
  return (
    <div className="glass-card p-6 slide-up">
      <div className="flex items-center gap-2 mb-4">
        <ScrollText size={16} className="text-primary" />
        <h4 className="text-sm font-semibold text-slate-500 uppercase tracking-wider">审计合规日志</h4>
      </div>
      <div className="space-y-2 max-h-64 overflow-y-auto">
        {traces.map((t) => (
          <div key={t.id} className="flex items-center gap-3 py-2 px-3 rounded-lg hover:bg-slate-50/60 text-sm transition-colors">
            <CheckCircle size={14} className="text-success shrink-0" />
            <span className="text-slate-600 flex-1">[{t.agent_name}] 执行完成</span>
            <span className="text-xs text-slate-400">{t.latency_ms}ms</span>
            <span className="text-xs text-slate-400">{t.tokens_used} tokens</span>
            <span className="text-[10px] text-slate-400">
              {t.created_at ? new Date(t.created_at).toLocaleTimeString('zh-CN') : '-'}
            </span>
          </div>
        ))}
        {traces.length === 0 && (
          <p className="text-sm text-slate-400 text-center py-8">暂无审计日志，请先创建 Mock Review</p>
        )}
      </div>
    </div>
  )
}
