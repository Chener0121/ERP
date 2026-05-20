// 通用分页响应
export interface PaginatedResponse<T> {
  items: T[]
  total: number
  page: number
  page_size: number
}

// 用户相关
export interface LoginRequest {
  username: string
  password: string
}

export interface TokenResponse {
  access_token: string
  refresh_token: string
  token_type: string
}

export interface UserInfo {
  id: number
  username: string
  real_name: string | null
  avatar: string | null
  role: string
  employee_id: number | null
}

// 部门
export interface Department {
  id: number
  name: string
  parent_id: number | null
  leader: string | null
  phone: string | null
  sort_order: number
  status: number
  created_at: string | null
  children?: Department[] | null
  employee_count?: number | null
}

// 岗位
export interface Position {
  id: number
  name: string
  code: string | null
  department_id: number | null
  level: number
  description: string | null
  status: number
  created_at: string | null
  department_name?: string | null
  employee_count?: number | null
}

// 员工
export interface Employee {
  id: number
  emp_no: string
  name: string
  gender: string | null
  birth_date: string | null
  id_card: string | null
  phone: string | null
  email: string | null
  address: string | null
  avatar: string | null
  department_id: number | null
  position_id: number | null
  hire_date: string
  leave_date: string | null
  status: string
  education: string | null
  emergency_contact: string | null
  emergency_phone: string | null
  remark: string | null
  created_at: string | null
  updated_at: string | null
  department_name?: string | null
  position_name?: string | null
}

// 考勤
export interface Attendance {
  id: number
  employee_id: number
  employee_name?: string | null
  date: string
  check_in_time: string | null
  check_out_time: string | null
  status: string
  work_hours: number | null
  remark: string | null
  created_at: string | null
}

// 请假
export interface Leave {
  id: number
  employee_id: number
  employee_name?: string | null
  leave_type: string
  start_date: string
  end_date: string
  days: number
  reason: string | null
  status: string
  approver_id: number | null
  approver_name?: string | null
  approve_time: string | null
  approve_remark: string | null
  created_at: string | null
  updated_at: string | null
}

// 薪资
export interface Salary {
  id: number
  employee_id: number
  employee_name?: string | null
  year_month: string
  base_salary: number
  position_allowance: number
  meal_allowance: number
  transport_allowance: number
  overtime_pay: number
  bonus: number
  absence_deduction: number
  insurance: number
  tax: number
  gross_salary: number
  net_salary: number
  status: string
  created_at: string | null
  updated_at: string | null
}

// 绩效
export interface Performance {
  id: number
  employee_id: number
  employee_name?: string | null
  reviewer_id: number
  reviewer_name?: string | null
  period: string
  work_score: number | null
  attitude_score: number | null
  ability_score: number | null
  teamwork_score: number | null
  total_score: number | null
  level: string | null
  comment: string | null
  status: string
  created_at: string | null
  updated_at: string | null
}

// 仪表盘
export interface DashboardStats {
  total_employees: number
  active_employees: number
  new_hires_this_month: number
  resigned_employees: number
  pending_leaves: number
}
