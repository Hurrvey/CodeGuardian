import { PieChart, Pie, Cell, ResponsiveContainer, Tooltip } from 'recharts'

const metricsData = [
  { label: '建议采纳率', value: 78, color: '#6366f1' },
  { label: '误报率', value: 12, color: '#ef4444' },
  { label: '上下文命中率', value: 89, color: '#10b981' },
  { label: '缺陷复发率', value: 5, color: '#f97316' },
]

const costData = [
  { name: 'GPT-4o', value: 2340, color: '#6366f1' },
  { name: 'Claude', value: 1820, color: '#8b5cf6' },
  { name: 'Mock', value: 0, color: '#94a3b8' },
]

export default function AgentOpsPanel() {
  return (
    <div className="glass-card p-6 slide-up">
      <h4 className="text-sm font-semibold text-slate-500 uppercase tracking-wider mb-4">AgentOps 评测指标</h4>
      <div className="grid grid-cols-4 gap-3 mb-4">
        {metricsData.map((m) => (
          <div key={m.label} className="text-center p-3 rounded-xl bg-slate-50/60">
            <p className="text-2xl font-bold" style={{ color: m.color }}>{m.value}%</p>
            <p className="text-[11px] text-slate-500 mt-1">{m.label}</p>
          </div>
        ))}
      </div>
      <div className="flex items-center justify-between pt-3 border-t border-slate-100">
        <div>
          <p className="text-xs text-slate-500">模型调用成本</p>
          <p className="text-lg font-bold text-slate-700">¥0.00 <span className="text-xs text-slate-400 font-normal">(Mock 模式)</span></p>
        </div>
        <div>
          <p className="text-xs text-slate-500">平均审查耗时</p>
          <p className="text-lg font-bold text-slate-700">1.2s</p>
        </div>
        <div>
          <p className="text-xs text-slate-500">Agent 执行成功率</p>
          <p className="text-lg font-bold text-success">100%</p>
        </div>
      </div>
    </div>
  )
}
