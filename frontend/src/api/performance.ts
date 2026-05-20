import api from './index'
import type { PaginatedResponse, Performance } from '@/types'

export function getPerformances(params?: Record<string, any>) {
  return api.get<PaginatedResponse<Performance>>('/performance/', { params })
}

export function createPerformance(data: Partial<Performance>) {
  return api.post<Performance>('/performance/', data)
}

export function getMyPerformances(params?: Record<string, any>) {
  return api.get<PaginatedResponse<Performance>>('/performance/my', { params })
}

export function getPerformance(id: number) {
  return api.get<Performance>(`/performance/${id}`)
}

export function updatePerformance(id: number, data: Partial<Performance>) {
  return api.put(`/performance/${id}`, data)
}
