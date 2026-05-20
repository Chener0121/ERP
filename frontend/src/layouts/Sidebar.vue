<template>
  <el-aside :width="collapsed ? '64px' : '220px'" class="sidebar">
    <div class="logo">
      <h2 v-if="!collapsed">员工管理系统</h2>
      <h2 v-else>EMS</h2>
    </div>
    <el-menu
      :default-active="activeMenu"
      :collapse="collapsed"
      router
      background-color="#304156"
      text-color="#bfcbd9"
      active-text-color="#409eff"
    >
      <template v-for="item in menuItems" :key="item.path">
        <el-menu-item :index="item.path">
          <el-icon><component :is="item.icon" /></el-icon>
          <span>{{ item.title }}</span>
        </el-menu-item>
      </template>
    </el-menu>
  </el-aside>
</template>

<script setup lang="ts">
import { computed } from 'vue'
import { useRoute } from 'vue-router'
import { useAppStore } from '@/stores/app'
import { useAuthStore } from '@/stores/auth'
import {
  Odometer, User, OfficeBuilding, Briefcase,
  Clock, Calendar, Money, TrendCharts, Setting,
} from '@element-plus/icons-vue'

const route = useRoute()
const appStore = useAppStore()
const authStore = useAuthStore()

const collapsed = computed(() => appStore.sidebarCollapsed)
const activeMenu = computed(() => route.path)

const allMenuItems = [
  { path: '/dashboard', title: '仪表盘', icon: 'Odometer', roles: [] },
  { path: '/employees', title: '员工管理', icon: 'User', roles: ['admin', 'hr', 'manager'] },
  { path: '/departments', title: '部门管理', icon: 'OfficeBuilding', roles: ['admin', 'hr'] },
  { path: '/positions', title: '岗位管理', icon: 'Briefcase', roles: ['admin', 'hr'] },
  { path: '/attendance', title: '考勤管理', icon: 'Clock', roles: [] },
  { path: '/leaves', title: '请假管理', icon: 'Calendar', roles: [] },
  { path: '/salaries', title: '薪资管理', icon: 'Money', roles: ['admin', 'hr'] },
  { path: '/performance', title: '绩效管理', icon: 'TrendCharts', roles: ['admin', 'hr', 'manager'] },
  { path: '/profile', title: '个人中心', icon: 'Setting', roles: [] },
]

const menuItems = computed(() => {
  return allMenuItems.filter((item) => {
    if (item.roles.length === 0) return true
    return authStore.hasRole(...item.roles)
  })
})
</script>

<style scoped>
.sidebar {
  background: #304156;
  transition: width 0.3s;
  overflow: hidden;
}
.logo {
  height: 60px;
  display: flex;
  align-items: center;
  justify-content: center;
  color: #fff;
  border-bottom: 1px solid #3d4d5e;
}
.logo h2 {
  margin: 0;
  font-size: 16px;
  white-space: nowrap;
}
.el-menu {
  border-right: none;
}
</style>
