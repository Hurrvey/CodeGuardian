/** CodeGuardian TypeScript types */

export interface ReviewListItem {
  id: number
  pr_number: number
  title: string
  repo: string
  author: string
  status: string
  quality_score: number | null
  risk_level: string | null
  change_summary: string | null
  created_at: string | null
  finished_at: string | null
}

export interface ReviewComment {
  id: number
  file_path: string
  line_number: number | null
  severity: string
  category: string
  confidence: number
  title: string
  body: string | null
  suggestion: string | null
  verification: string | null
  evidence: string | null
  classification: string
  rule_id: string | null
  created_at: string | null
}

export interface AgentTrace {
  id: number
  agent_name: string
  status: string
  latency_ms: number | null
  tokens_used: number | null
  output_summary: string | null
  error_message: string | null
  created_at: string | null
}

export interface QualityReport {
  id: number
  summary: string | null
  quality_score: number | null
  quality_gate_status: string | null
  risk_count_high: number
  risk_count_medium: number
  risk_count_low: number
  must_fix_count: number
  suggestion_count: number
  manual_confirm_count: number
  test_suggestion_count: number
  defect_score: number | null
  security_score: number | null
  test_score: number | null
  architecture_score: number | null
  convention_score: number | null
}

export interface PRInfo {
  id: number
  provider: string
  repo_owner: string
  repo_name: string
  pr_number: number
  title: string
  author: string
  source_branch: string | null
  target_branch: string | null
  status: string
}

export interface ReviewDetail {
  review: {
    id: number
    pull_request_id: number
    status: string
    quality_score: number | null
    risk_level: string | null
    change_summary: string | null
    started_at: string | null
    finished_at: string | null
    created_at: string | null
  }
  pr: PRInfo | null
  comments: ReviewComment[]
  quality_report: QualityReport | null
  agent_traces: AgentTrace[]
}
