import { Shield, LayoutDashboard, GitPullRequest, Bot, BookOpen, Activity, ScrollText, Settings } from 'lucide-react'

const navItems = [
  { icon: LayoutDashboard, label: '审查驾驶舱', id: 'dashboard', active: true },
  { icon: GitPullRequest, label: 'PR 队列', id: 'pr-queue' },
  { icon: Bot, label: '多 Agent 工作流', id: 'agents' },
  { icon: BookOpen, label: '规则与质量门禁', id: 'rules' },
  { icon: Activity, label: 'AgentOps 评测', id: 'agentops' },
  { icon: Shield, label: '安全与权限', id: 'security' },
  { icon: ScrollText, label: '审计日志', id: 'audit' },
  { icon: Settings, label: '团队策略配置', id: 'policy' },
]

export default function Sidebar() {
  return (
    <aside className="fixed left-0 top-0 bottom-0 w-60 bg-sidebar text-white flex flex-col z-50">
      {/* Logo */}
      <div className="flex items-center gap-3 px-5 py-5 border-b border-white/10">
        <div className="w-9 h-9 rounded-xl gradient-bg flex items-center justify-center">
          <Shield size={20} className="text-white" />
        </div>
        <div>
          <h1 className="text-base font-bold tracking-tight">CodeGuardian</h1>
          <p className="text-[10px] text-slate-400 tracking-wider uppercase">Enterprise Code Review</p>
        </div>
      </div>

      {/* Navigation */}
      <nav className="flex-1 py-4 px-3 space-y-1 overflow-y-auto">
        {navItems.map((item) => (
          <button
            key={item.id}
            className={`w-full flex items-center gap-3 px-3 py-2.5 rounded-xl text-sm transition-all duration-200 ${
              item.active
                ? 'bg-white/10 text-white font-medium'
                : 'text-slate-400 hover:bg-white/5 hover:text-slate-200'
            }`}
          >
            <item.icon size={18} strokeWidth={item.active ? 2.2 : 1.8} />
            <span>{item.label}</span>
          </button>
        ))}
      </nav>

      {/* Footer */}
      <div className="px-5 py-4 border-t border-white/10">
        <div className="flex items-center gap-3">
          <div className="w-8 h-8 rounded-full bg-gradient-to-br from-indigo-400 to-purple-500 flex items-center justify-center text-xs font-bold">
            Z
          </div>
          <div>
            <p className="text-sm font-medium">张三</p>
            <p className="text-[11px] text-slate-400">Tech Lead</p>
          </div>
        </div>
      </div>
    </aside>
  )
}
