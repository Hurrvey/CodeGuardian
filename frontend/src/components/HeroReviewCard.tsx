import { GitPullRequest, GitBranch, User, Clock, AlertTriangle } from 'lucide-react'
import type { ReviewDetail } from '../types/review'

interface Props {
  data: ReviewDetail | null
}

export default function HeroReviewCard({ data }: Props) {
  if (!data) {
    return (
      <div className="glass-card p-6 col-span-2 animate-pulse">
        <div className="h-6 bg-slate-200 rounded w-1/3 mb-4"></div>
        <div className="h-4 bg-slate-200 rounded w-2/3 mb-2"></div>
        <div className="h-4 bg-slate-200 rounded w-1/2"></div>
      </div>
    )
  }

  const { review, pr } = data
  const riskColors: Record<string, string> = {
    high: 'bg-risk-high/10 text-risk-high border-risk-high/30',
    medium: 'bg-risk-medium/10 text-risk-medium border-risk-medium/30',
    low: 'bg-risk-low/10 text-risk-low border-risk-low/30',
  }
  const riskStyle = riskColors[review.risk_level || 'low'] || riskColors.low

  return (
    <div className="glass-card p-6 col-span-2 slide-up">
      <div className="flex items-start justify-between mb-4">
        <div className="flex items-center gap-3">
          <div className="w-10 h-10 rounded-xl gradient-bg flex items-center justify-center">
            <GitPullRequest size={20} className="text-white" />
          </div>
          <div>
            <div className="flex items-center gap-2">
              <h3 className="text-lg font-bold text-slate-800">PR #{pr?.pr_number}</h3>
              <span className={`status-badge border ${riskStyle}`}>
                <AlertTriangle size={12} />
                {review.risk_level?.toUpperCase()} RISK
              </span>
            </div>
            <p className="text-sm text-slate-600 mt-0.5">{pr?.title}</p>
          </div>
        </div>
        <span className={`px-3 py-1 rounded-lg text-xs font-semibold ${
          review.status === 'completed' ? 'bg-success/10 text-success' : 'bg-warning/10 text-warning'
        }`}>
          {review.status === 'completed' ? '✓ 审查完成' : '⏳ 审查中'}
        </span>
      </div>

      <div className="grid grid-cols-4 gap-4 mt-4">
        <div className="flex items-center gap-2 text-sm text-slate-600">
          <User size={14} className="text-slate-400" />
          <span>{pr?.author}</span>
        </div>
        <div className="flex items-center gap-2 text-sm text-slate-600">
          <GitBranch size={14} className="text-slate-400" />
          <span className="truncate">{pr?.source_branch} → {pr?.target_branch}</span>
        </div>
        <div className="flex items-center gap-2 text-sm text-slate-600">
          <span className="text-slate-400 text-xs">REPO</span>
          <span>{pr?.repo_owner}/{pr?.repo_name}</span>
        </div>
        <div className="flex items-center gap-2 text-sm text-slate-600">
          <Clock size={14} className="text-slate-400" />
          <span>{review.finished_at ? new Date(review.finished_at).toLocaleString('zh-CN') : '-'}</span>
        </div>
      </div>

      {review.change_summary && (
        <p className="mt-4 text-sm text-slate-600 bg-slate-50/60 rounded-xl px-4 py-3 border border-slate-100">
          📝 {review.change_summary}
        </p>
      )}
    </div>
  )
}
