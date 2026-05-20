import api from './index'
import type { PaginatedResponse, Attendance } from '@/types'

export function checkIn(data?: { remark?: string }) {
  return api.post('/attendance/check-in', data)
}

export function checkOut(data?: { remark?: string }) {
  return api.post('/attendance/check-out', data)
}

export function getTodayAttendance() {
  return api.get('/attendance/today')
}

export function getAttendanceRecords(params: Record<string, any>) {
  return api.get<PaginatedResponse<Attendance>>('/attendance/records', { params })
}

export function getMyAttendance(params?: Record<string, any>) {
  return api.get<PaginatedResponse<Attendance>>('/attendance/my-records', { params })
}

export function getAttendanceStatistics(params?: Record<string, any>) {
  return api.get('/attendance/statistics', { params })
}
