import { Search, Bell, RefreshCw } from 'lucide-react'

interface TopbarProps {
  onCreateMockReview: () => void
  loading?: boolean
}

export default function Topbar({ onCreateMockReview, loading }: TopbarProps) {
  return (
    <header className="h-16 flex items-center justify-between px-6 border-b border-slate-200/60 bg-white/40 backdrop-blur-md">
      <div className="flex items-center gap-4">
        <h2 className="text-lg font-semibold text-slate-800">审查驾驶舱</h2>
        <span className="text-xs text-slate-400">/ Dashboard</span>
      </div>

      <div className="flex items-center gap-3">
        {/* Search */}
        <div className="relative">
          <Search size={16} className="absolute left-3 top-1/2 -translate-y-1/2 text-slate-400" />
          <input
            type="text"
            placeholder="搜索 PR / 仓库 / 规则..."
            className="pl-9 pr-4 py-2 w-72 rounded-xl bg-white/60 border border-slate-200/60 text-sm placeholder:text-slate-400 focus:outline-none focus:ring-2 focus:ring-primary/20 focus:border-primary/40 transition-all"
          />
        </div>

        {/* Create Mock Review */}
        <button
          onClick={onCreateMockReview}
          disabled={loading}
          className="flex items-center gap-2 px-4 py-2 rounded-xl gradient-bg text-white text-sm font-medium hover:opacity-90 transition-all disabled:opacity-50 shadow-lg shadow-primary/20"
        >
          <RefreshCw size={14} className={loading ? 'animate-spin' : ''} />
          {loading ? '审查中...' : '创建 Mock Review'}
        </button>

        {/* Notifications */}
        <button className="relative p-2 rounded-xl hover:bg-white/60 transition-all">
          <Bell size={18} className="text-slate-500" />
          <span className="absolute top-1.5 right-1.5 w-2 h-2 rounded-full bg-risk-high pulse-dot"></span>
        </button>
      </div>
    </header>
  )
}
