import { Bug, Shield, FlaskConical, BookCheck } from 'lucide-react'
import type { QualityReport } from '../types/review'

interface Props {
  report: QualityReport | null
  totalComments: number
}

export default function KpiCards({ report, totalComments }: Props) {
  if (!report) return null

  const cards = [
    {
      icon: Bug,
      label: '发现问题',
      value: totalComments,
      sub: `${report.must_fix_count} 必须修复`,
      color: 'text-risk-high',
      bg: 'bg-risk-high/10',
    },
    {
      icon: Shield,
      label: '高风险',
      value: report.risk_count_high,
      sub: `${report.risk_count_medium} 中风险`,
      color: 'text-risk-medium',
      bg: 'bg-risk-medium/10',
    },
    {
      icon: FlaskConical,
      label: '测试建议',
      value: report.test_suggestion_count,
      sub: '自动生成',
      color: 'text-risk-low',
      bg: 'bg-risk-low/10',
    },
    {
      icon: BookCheck,
      label: '质量评分',
      value: report.quality_score || 0,
      sub: report.quality_gate_status?.replace('_', ' ').toUpperCase() || '-',
      color: 'text-primary',
      bg: 'bg-primary/10',
    },
  ]

  return (
    <div className="grid grid-cols-4 gap-4">
      {cards.map((card) => (
        <div key={card.label} className="glass-card p-5 slide-up">
          <div className="flex items-center justify-between mb-3">
            <span className="text-xs font-semibold text-slate-500 uppercase tracking-wider">{card.label}</span>
            <div className={`w-8 h-8 rounded-lg ${card.bg} flex items-center justify-center`}>
              <card.icon size={16} className={card.color} />
            </div>
          </div>
          <p className="text-2xl font-bold text-slate-800">{card.value}</p>
          <p className="text-xs text-slate-400 mt-1">{card.sub}</p>
        </div>
      ))}
    </div>
  )
}
