import api from './index'
import type { Department } from '@/types'

export function getDepartmentTree() {
  return api.get<Department[]>('/departments/tree')
}

export function getDepartmentsFlat(params?: Record<string, any>) {
  return api.get('/departments/flat', { params })
}

export function createDepartment(data: Partial<Department>) {
  return api.post<Department>('/departments/', data)
}

export function updateDepartment(id: number, data: Partial<Department>) {
  return api.put<Department>(`/departments/${id}`, data)
}

export function deleteDepartment(id: number) {
  return api.delete(`/departments/${id}`)
}
