import api from './index'
import type { PaginatedResponse, Employee } from '@/types'

export function getEmployees(params: Record<string, any>) {
  return api.get<PaginatedResponse<Employee>>('/employees/', { params })
}

export function getEmployee(id: number) {
  return api.get<Employee>(`/employees/${id}`)
}

export function createEmployee(data: Partial<Employee>) {
  return api.post<Employee>('/employees/', data)
}

export function updateEmployee(id: number, data: Partial<Employee>) {
  return api.put<Employee>(`/employees/${id}`, data)
}

export function deleteEmployee(id: number) {
  return api.delete(`/employees/${id}`)
}

export function uploadAvatar(id: number, file: File) {
  const formData = new FormData()
  formData.append('file', file)
  return api.post(`/employees/${id}/avatar`, formData)
}
