import { createRouter, createWebHistory } from 'vue-router'
import type { RouteRecordRaw } from 'vue-router'

const routes: RouteRecordRaw[] = [
  {
    path: '/login',
    name: 'Login',
    component: () => import('@/views/login/LoginPage.vue'),
    meta: { title: '登录', requiresAuth: false },
  },
  {
    path: '/',
    component: () => import('@/layouts/DefaultLayout.vue'),
    redirect: '/dashboard',
    children: [
      {
        path: 'dashboard',
        name: 'Dashboard',
        component: () => import('@/views/dashboard/DashboardPage.vue'),
        meta: { title: '仪表盘', icon: 'Odometer' },
      },
      {
        path: 'employees',
        name: 'EmployeeList',
        component: () => import('@/views/employee/EmployeeList.vue'),
        meta: { title: '员工管理', icon: 'User', roles: ['admin', 'hr', 'manager'] },
      },
      {
        path: 'employees/add',
        name: 'EmployeeAdd',
        component: () => import('@/views/employee/EmployeeForm.vue'),
        meta: { title: '添加员工', roles: ['admin', 'hr'], hidden: true },
      },
      {
        path: 'employees/edit/:id',
        name: 'EmployeeEdit',
        component: () => import('@/views/employee/EmployeeForm.vue'),
        meta: { title: '编辑员工', roles: ['admin', 'hr'], hidden: true },
      },
      {
        path: 'employees/:id',
        name: 'EmployeeDetail',
        component: () => import('@/views/employee/EmployeeDetail.vue'),
        meta: { title: '员工详情', hidden: true },
      },
      {
        path: 'departments',
        name: 'DepartmentList',
        component: () => import('@/views/department/DepartmentList.vue'),
        meta: { title: '部门管理', icon: 'OfficeBuilding', roles: ['admin', 'hr'] },
      },
      {
        path: 'positions',
        name: 'PositionList',
        component: () => import('@/views/position/PositionList.vue'),
        meta: { title: '岗位管理', icon: 'Briefcase', roles: ['admin', 'hr'] },
      },
      {
        path: 'attendance',
        name: 'AttendanceRecords',
        component: () => import('@/views/attendance/AttendanceRecords.vue'),
        meta: { title: '考勤管理', icon: 'Clock' },
      },
      {
        path: 'leaves',
        name: 'LeaveList',
        component: () => import('@/views/leave/LeaveList.vue'),
        meta: { title: '请假管理', icon: 'Calendar' },
      },
      {
        path: 'leaves/apply',
        name: 'LeaveApply',
        component: () => import('@/views/leave/LeaveForm.vue'),
        meta: { title: '申请请假', hidden: true },
      },
      {
        path: 'salaries',
        name: 'SalaryList',
        component: () => import('@/views/salary/SalaryList.vue'),
        meta: { title: '薪资管理', icon: 'Money', roles: ['admin', 'hr'] },
      },
      {
        path: 'my-salary',
        name: 'MySalary',
        component: () => import('@/views/salary/SalaryList.vue'),
        meta: { title: '我的薪资', icon: 'Money', roles: ['employee'], hidden: true },
      },
      {
        path: 'performance',
        name: 'PerformanceList',
        component: () => import('@/views/performance/PerformanceList.vue'),
        meta: { title: '绩效管理', icon: 'TrendCharts' },
      },
      {
        path: 'profile',
        name: 'Profile',
        component: () => import('@/views/profile/ProfilePage.vue'),
        meta: { title: '个人中心', icon: 'Setting', hidden: true },
      },
    ],
  },
]

const router = createRouter({
  history: createWebHistory(),
  routes,
})

router.beforeEach((to, _from, next) => {
  const token = localStorage.getItem('access_token')
  if (to.meta.requiresAuth === false) {
    if (token && to.name === 'Login') {
      next({ name: 'Dashboard' })
    } else {
      next()
    }
    return
  }
  if (!token) {
    next({ name: 'Login' })
    return
  }
  next()
})

export default router
