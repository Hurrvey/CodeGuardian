import { AlertTriangle, Lightbulb, Eye } from 'lucide-react'
import type { ReviewComment } from '../types/review'

interface Props {
  comments: ReviewComment[]
}

export default function ReviewFindingsPanel({ comments }: Props) {
  const getClassInfo = (cls: string) => {
    if (cls === 'must_fix') return { Icon: AlertTriangle, color: 'text-risk-high', label: '必须修复' }
    if (cls === 'suggestion') return { Icon: Lightbulb, color: 'text-risk-medium', label: '建议优化' }
    return { Icon: Eye, color: 'text-primary', label: '需要人工确认' }
  }

  return (
    <div className="glass-card p-6 slide-up">
      <h4 className="text-sm font-semibold text-slate-500 uppercase tracking-wider mb-4">
        结构化 Review 评论 ({comments.length})
      </h4>
      <div className="space-y-4">
        {comments.map((c) => {
          const { Icon, color, label } = getClassInfo(c.classification)
          const border = c.severity === 'high' ? 'border-risk-high/30 bg-risk-high/5' : c.severity === 'medium' ? 'border-risk-medium/30 bg-risk-medium/5' : 'border-risk-low/30 bg-risk-low/5'
          return (
            <div key={c.id} className={`rounded-xl border p-4 ${border} transition-all hover:shadow-md`}>
              <div className="flex items-start justify-between mb-2">
                <div className="flex items-center gap-2">
                  <Icon size={16} className={color} />
                  <span className={`text-xs font-bold ${color} uppercase`}>{label}</span>
                  <span className="status-badge bg-slate-100 text-slate-600 text-[10px]">{c.severity.toUpperCase()}</span>
                </div>
                <span className="text-xs text-slate-400">置信度 {Math.round(c.confidence * 100)}%</span>
              </div>
              <h5 className="text-sm font-bold text-slate-800 mb-2">{c.title}</h5>
              <div className="text-xs text-slate-500 mb-2 flex items-center gap-3">
                <span>📄 {c.file_path}:{c.line_number}</span>
                {c.rule_id && <span className="text-primary font-medium">规则 {c.rule_id}</span>}
              </div>
              {c.body && <p className="text-sm text-slate-600 mb-2"><strong>风险原因：</strong>{c.body}</p>}
              {c.suggestion && <p className="text-sm text-slate-600 mb-2"><strong>修复建议：</strong>{c.suggestion}</p>}
              {c.evidence && <p className="text-xs text-slate-500 mb-2">📎 证据: {c.evidence}</p>}
              {c.verification && (
                <div className="mt-2 pt-2 border-t border-slate-200/60">
                  <p className="text-xs text-slate-500"><strong>验证方式：</strong>{c.verification}</p>
                </div>
              )}
            </div>
          )
        })}
      </div>
    </div>
  )
}
