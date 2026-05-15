import { BarChart, Bar, XAxis, YAxis, Tooltip, ResponsiveContainer, Cell } from 'recharts'

const data = [
  { name: 'payment', high: 3, medium: 5, low: 2 },
  { name: 'order', high: 2, medium: 4, low: 3 },
  { name: 'auth', high: 4, medium: 2, low: 1 },
  { name: 'user', high: 1, medium: 3, low: 4 },
  { name: 'refund', high: 2, medium: 1, low: 2 },
  { name: 'invoice', high: 0, medium: 2, low: 3 },
]

export default function RiskHeatmap() {
  return (
    <div className="glass-card p-6 slide-up">
      <h4 className="text-sm font-semibold text-slate-500 uppercase tracking-wider mb-4">风险热点矩阵</h4>
      <ResponsiveContainer width="100%" height={200}>
        <BarChart data={data} barGap={2}>
          <XAxis dataKey="name" tick={{ fontSize: 11, fill: '#94a3b8' }} axisLine={false} tickLine={false} />
          <YAxis tick={{ fontSize: 11, fill: '#94a3b8' }} axisLine={false} tickLine={false} />
          <Tooltip contentStyle={{ borderRadius: 12, border: 'none', boxShadow: '0 4px 20px rgba(0,0,0,0.1)' }} />
          <Bar dataKey="high" stackId="a" fill="#ef4444" radius={[0, 0, 0, 0]} name="High" />
          <Bar dataKey="medium" stackId="a" fill="#f97316" name="Medium" />
          <Bar dataKey="low" stackId="a" fill="#3b82f6" radius={[4, 4, 0, 0]} name="Low" />
        </BarChart>
      </ResponsiveContainer>
    </div>
  )
}
