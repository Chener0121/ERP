import api from './index'
import type { PaginatedResponse, Position } from '@/types'

export function getPositions(params?: Record<string, any>) {
  return api.get<PaginatedResponse<Position>>('/positions/', { params })
}

export function createPosition(data: Partial<Position>) {
  return api.post<Position>('/positions/', data)
}

export function updatePosition(id: number, data: Partial<Position>) {
  return api.put<Position>(`/positions/${id}`, data)
}

export function deletePosition(id: number) {
  return api.delete(`/positions/${id}`)
}
