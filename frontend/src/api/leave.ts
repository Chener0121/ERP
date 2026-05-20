import api from './index'
import type { PaginatedResponse, Leave } from '@/types'

export function getLeaves(params?: Record<string, any>) {
  return api.get<PaginatedResponse<Leave>>('/leaves/', { params })
}

export function createLeave(data: Partial<Leave>) {
  return api.post<Leave>('/leaves/', data)
}

export function getMyLeaves(params?: Record<string, any>) {
  return api.get<PaginatedResponse<Leave>>('/leaves/my', { params })
}

export function approveLeave(id: number, data?: { remark?: string }) {
  return api.put(`/leaves/${id}/approve`, data)
}

export function rejectLeave(id: number, data?: { remark?: string }) {
  return api.put(`/leaves/${id}/reject`, data)
}
