/** API client for CodeGuardian backend */

import axios from 'axios'
import type { ReviewListItem, ReviewDetail } from '../types/review'

const API_BASE = import.meta.env.VITE_API_BASE_URL || 'http://localhost:5555'

const api = axios.create({
  baseURL: API_BASE,
  timeout: 30000,
  headers: { 'Content-Type': 'application/json' },
})

export async function fetchReviews(): Promise<ReviewListItem[]> {
  const { data } = await api.get('/api/reviews')
  return data
}

export async function fetchReviewDetail(reviewId: number): Promise<ReviewDetail> {
  const { data } = await api.get(`/api/reviews/${reviewId}`)
  return data
}

export async function createMockReview(): Promise<any> {
  const { data } = await api.post('/api/mock/reviews')
  return data
}

export async function rerunReview(reviewId: number): Promise<any> {
  const { data } = await api.post(`/api/reviews/${reviewId}/rerun`)
  return data
}

export async function fetchAgentTraces(reviewId: number): Promise<any> {
  const { data } = await api.get(`/api/reviews/${reviewId}/agents`)
  return data
}

export async function fetchReport(reviewId: number): Promise<any> {
  const { data } = await api.get(`/api/reports/${reviewId}`)
  return data
}

export async function fetchAuditLogs(page: number = 1): Promise<any> {
  const { data } = await api.get(`/api/audit-logs?page=${page}`)
  return data
}

export default api
