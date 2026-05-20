import api from './index'
import type { PaginatedResponse, Salary } from '@/types'

export function getSalaries(params?: Record<string, any>) {
  return api.get<PaginatedResponse<Salary>>('/salaries/', { params })
}

export function generateSalaries(data: { year_month: string; department_id?: number }) {
  return api.post('/salaries/generate', data)
}

export function getMySalaries(params?: Record<string, any>) {
  return api.get<PaginatedResponse<Salary>>('/salaries/my', { params })
}

export function getSalary(id: number) {
  return api.get<Salary>(`/salaries/${id}`)
}

export function updateSalary(id: number, data: Partial<Salary>) {
  return api.put(`/salaries/${id}`, data)
}

export function confirmSalary(id: number) {
  return api.put(`/salaries/${id}/confirm`)
}
