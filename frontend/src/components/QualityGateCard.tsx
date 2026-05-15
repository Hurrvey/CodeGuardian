import type { QualityReport } from '../types/review'

interface Props {
  report: QualityReport | null
}

const gateLabels: Record<string, { label: string; color: string; icon: string }> = {
  pass: { label: 'PASS', color: 'text-success bg-success/10 border-success/30', icon: '✓' },
  conditional_pass: { label: 'CONDITIONAL PASS', color: 'text-warning bg-warning/10 border-warning/30', icon: '⚠' },
  fail: { label: 'FAIL', color: 'text-danger bg-danger/10 border-danger/30', icon: '✗' },
  manual_review_required: { label: 'MANUAL REVIEW', color: 'text-primary bg-primary/10 border-primary/30', icon: '👁' },
}

export default function QualityGateCard({ report }: Props) {
  if (!report) return null

  const gate = gateLabels[report.quality_gate_status || 'fail'] || gateLabels.fail
  const score = report.quality_score || 0

  const dimensions = [
    { label: '缺陷风险', score: report.defect_score, weight: '30%', color: '#ef4444' },
    { label: '安全风险', score: report.security_score, weight: '30%', color: '#f97316' },
    { label: '测试覆盖', score: report.test_score, weight: '20%', color: '#3b82f6' },
    { label: '架构一致性', score: report.architecture_score, weight: '10%', color: '#8b5cf6' },
    { label: '代码规范', score: report.convention_score, weight: '10%', color: '#10b981' },
  ]

  return (
    <div className="glass-card p-6 slide-up">
      <h4 className="text-sm font-semibold text-slate-500 uppercase tracking-wider mb-4">质量门禁</h4>

      {/* Score Circle */}
      <div className="flex items-center gap-6 mb-5">
        <div className="relative w-20 h-20">
          <svg className="w-20 h-20 -rotate-90" viewBox="0 0 80 80">
            <circle cx="40" cy="40" r="34" fill="none" stroke="#e2e8f0" strokeWidth="6" />
            <circle
              cx="40" cy="40" r="34" fill="none"
              stroke="url(#scoreGrad)"
              strokeWidth="6"
              strokeLinecap="round"
              strokeDasharray={`${(score / 100) * 213.6} 213.6`}
            />
            <defs>
              <linearGradient id="scoreGrad" x1="0" y1="0" x2="1" y2="1">
                <stop offset="0%" stopColor="#6366f1" />
                <stop offset="100%" stopColor="#8b5cf6" />
              </linearGradient>
            </defs>
          </svg>
          <div className="absolute inset-0 flex items-center justify-center">
            <span className="text-xl font-bold text-slate-800">{score}</span>
          </div>
        </div>
        <div>
          <span className={`status-badge border text-sm ${gate.color}`}>
            {gate.icon} {gate.label}
          </span>
          <p className="text-xs text-slate-500 mt-2">{report.summary}</p>
        </div>
      </div>

      {/* Dimension Bars */}
      <div className="space-y-2.5">
        {dimensions.map((dim) => (
          <div key={dim.label} className="flex items-center gap-2">
            <span className="text-xs text-slate-500 w-20 shrink-0">{dim.label}</span>
            <div className="flex-1 h-2 rounded-full bg-slate-100 overflow-hidden">
              <div
                className="h-full rounded-full transition-all duration-700"
                style={{ width: `${dim.score || 0}%`, backgroundColor: dim.color }}
              />
            </div>
            <span className="text-xs font-semibold text-slate-600 w-8 text-right">{dim.score}</span>
            <span className="text-[10px] text-slate-400 w-8">{dim.weight}</span>
          </div>
        ))}
      </div>

      {/* Risk Counts */}
      <div className="flex gap-3 mt-4 pt-4 border-t border-slate-100">
        <div className="flex items-center gap-1.5 text-xs">
          <span className="w-2 h-2 rounded-full bg-risk-high"></span>
          <span className="text-slate-500">High: {report.risk_count_high}</span>
        </div>
        <div className="flex items-center gap-1.5 text-xs">
          <span className="w-2 h-2 rounded-full bg-risk-medium"></span>
          <span className="text-slate-500">Medium: {report.risk_count_medium}</span>
        </div>
        <div className="flex items-center gap-1.5 text-xs">
          <span className="w-2 h-2 rounded-full bg-risk-low"></span>
          <span className="text-slate-500">Low: {report.risk_count_low}</span>
        </div>
      </div>
    </div>
  )
}
