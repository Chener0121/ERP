import api from './index'
import type { DashboardStats } from '@/types'

export function getDashboardStats() {
  return api.get<DashboardStats>('/dashboard/stats')
}

export function getDepartmentDistribution() {
  return api.get('/dashboard/department-distribution')
}

export function getAttendanceSummary() {
  return api.get('/dashboard/attendance-summary')
}

export function getRecentActivities() {
  return api.get('/dashboard/recent-activities')
}
