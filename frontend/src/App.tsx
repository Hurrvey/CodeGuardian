import { useState, useEffect, useCallback } from 'react'
import Sidebar from './components/Sidebar'
import Topbar from './components/Topbar'
import HeroReviewCard from './components/HeroReviewCard'
import QualityGateCard from './components/QualityGateCard'
import AgentWorkflowCard from './components/AgentWorkflowCard'
import KpiCards from './components/KpiCards'
import RiskAnnotatedDiff from './components/RiskAnnotatedDiff'
import ReviewFindingsPanel from './components/ReviewFindingsPanel'
import RiskHeatmap from './components/RiskHeatmap'
import AgentOpsPanel from './components/AgentOpsPanel'
import AuditPanel from './components/AuditPanel'
import { fetchReviews, fetchReviewDetail, createMockReview } from './api/client'
import type { ReviewDetail, ReviewListItem } from './types/review'

export default function App() {
  const [reviews, setReviews] = useState<ReviewListItem[]>([])
  const [detail, setDetail] = useState<ReviewDetail | null>(null)
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState<string | null>(null)

  const loadReviews = useCallback(async () => {
    try {
      const data = await fetchReviews()
      setReviews(data)
      if (data.length > 0) {
        const d = await fetchReviewDetail(data[0].id)
        setDetail(d)
      }
    } catch (e: any) {
      console.log('No reviews yet')
    }
  }, [])

  useEffect(() => {
    loadReviews()
  }, [loadReviews])

  const handleCreateMockReview = async () => {
    setLoading(true)
    setError(null)
    try {
      const result = await createMockReview()
      await loadReviews()
    } catch (e: any) {
      setError(e.message || '创建失败')
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="flex min-h-screen">
      <Sidebar />
      <main className="flex-1 ml-60">
        <Topbar onCreateMockReview={handleCreateMockReview} loading={loading} />
        <div className="p-6 space-y-6 fade-in">
          {error && (
            <div className="bg-danger/10 border border-danger/30 text-danger rounded-xl px-4 py-3 text-sm">
              ⚠ {error}. 请确保后端服务已启动 (http://localhost:5555)
            </div>
          )}

          {/* Empty State */}
          {!detail && !loading && (
            <div className="glass-card p-16 text-center">
              <div className="w-20 h-20 rounded-2xl gradient-bg flex items-center justify-center mx-auto mb-6">
                <span className="text-3xl">🛡️</span>
              </div>
              <h3 className="text-xl font-bold text-slate-800 mb-2">欢迎使用 CodeGuardian</h3>
              <p className="text-slate-500 mb-6 max-w-md mx-auto">
                企业级智能代码审查与研发质量治理 Agent 系统。<br/>
                点击上方「创建 Mock Review」开始体验审查驾驶舱。
              </p>
              <button
                onClick={handleCreateMockReview}
                disabled={loading}
                className="px-6 py-3 rounded-xl gradient-bg text-white font-medium hover:opacity-90 transition-all shadow-lg shadow-primary/20"
              >
                🚀 创建第一个 Mock Review
              </button>
            </div>
          )}

          {/* Dashboard Content */}
          {detail && (
            <>
              {/* Row 1: Hero + Quality Gate */}
              <div className="grid grid-cols-3 gap-6">
                <HeroReviewCard data={detail} />
                <QualityGateCard report={detail.quality_report} />
              </div>

              {/* Row 2: KPI Cards */}
              <KpiCards report={detail.quality_report} totalComments={detail.comments.length} />

              {/* Row 3: Agent Workflow + Risk Heatmap */}
              <div className="grid grid-cols-2 gap-6">
                <AgentWorkflowCard traces={detail.agent_traces} />
                <RiskHeatmap />
              </div>

              {/* Row 4: Risk Annotated Diff */}
              <RiskAnnotatedDiff data={detail} />

              {/* Row 5: Review Findings */}
              <ReviewFindingsPanel comments={detail.comments} />

              {/* Row 6: AgentOps + Audit */}
              <div className="grid grid-cols-2 gap-6">
                <AgentOpsPanel />
                <AuditPanel traces={detail.agent_traces} />
              </div>
            </>
          )}
        </div>
      </main>
    </div>
  )
}
