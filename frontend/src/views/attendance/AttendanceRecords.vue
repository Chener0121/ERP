<template>
  <div class="page-container">
    <div class="page-header">
      <h3>考勤管理</h3>
    </div>

    <!-- 签到签退区域 -->
    <el-card shadow="hover" style="margin-bottom: 20px">
      <div style="display: flex; gap: 16px; align-items: center">
        <el-button type="success" size="large" @click="handleCheckIn" :disabled="todayInfo.checked_in">
          {{ todayInfo.checked_in ? '已签到' : '签到' }}
        </el-button>
        <el-button type="warning" size="large" @click="handleCheckOut" :disabled="!todayInfo.checked_in || todayInfo.checked_out">
          {{ todayInfo.checked_out ? '已签退' : '签退' }}
        </el-button>
        <div v-if="todayInfo.check_in_time" style="color: #67c23a">签到时间: {{ formatTime(todayInfo.check_in_time) }}</div>
        <div v-if="todayInfo.check_out_time" style="color: #e6a23c">签退时间: {{ formatTime(todayInfo.check_out_time) }}</div>
      </div>
    </el-card>

    <!-- 考勤记录 -->
    <div class="search-bar">
      <el-date-picker v-model="dateRange" type="daterange" range-separator="至" start-placeholder="开始日期" end-placeholder="结束日期" value-format="YYYY-MM-DD" />
      <el-select v-model="searchStatus" placeholder="状态" clearable style="width: 120px">
        <el-option label="正常" value="normal" />
        <el-option label="迟到" value="late" />
        <el-option label="早退" value="early" />
        <el-option label="缺勤" value="absent" />
      </el-select>
      <el-button type="primary" @click="loadRecords">查询</el-button>
    </div>

    <el-table :data="records" stripe border v-loading="loading">
      <el-table-column prop="date" label="日期" width="120" />
      <el-table-column prop="employee_name" label="员工" width="100" />
      <el-table-column label="签到时间" width="180">
        <template #default="{ row }">{{ formatTime(row.check_in_time) }}</template>
      </el-table-column>
      <el-table-column label="签退时间" width="180">
        <template #default="{ row }">{{ formatTime(row.check_out_time) }}</template>
      </el-table-column>
      <el-table-column prop="work_hours" label="工时(h)" width="90" />
      <el-table-column prop="status" label="状态" width="80">
        <template #default="{ row }">
          <el-tag :type="statusColor(row.status)" size="small">{{ statusText(row.status) }}</el-tag>
        </template>
      </el-table-column>
    </el-table>

    <div class="pagination-wrapper">
      <el-pagination v-model:current-page="page" v-model:page-size="pageSize" :total="total" layout="total, prev, pager, next" @change="loadRecords" />
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { checkIn, checkOut, getTodayAttendance, getMyAttendance, getAttendanceRecords } from '@/api/attendance'
import { useAuthStore } from '@/stores/auth'
import { ElMessage } from 'element-plus'

const authStore = useAuthStore()
const loading = ref(false)
const records = ref<any[]>([])
const total = ref(0)
const page = ref(1)
const pageSize = ref(20)
const dateRange = ref<string[]>([])
const searchStatus = ref('')

const todayInfo = ref<any>({ checked_in: false, checked_out: false })

function formatTime(t: string | null) {
  return t ? new Date(t).toLocaleString('zh-CN') : '-'
}
function statusText(s: string) {
  const m: Record<string, string> = { normal: '正常', late: '迟到', early: '早退', absent: '缺勤', leave: '请假' }
  return m[s] || s
}
function statusColor(s: string) {
  const m: Record<string, string> = { normal: 'success', late: 'warning', early: 'warning', absent: 'danger', leave: 'info' }
  return m[s] || ''
}

async function loadToday() {
  try {
    const res = await getTodayAttendance()
    todayInfo.value = res.data
  } catch {}
}

async function loadRecords() {
  loading.value = true
  try {
    const isAdmin = authStore.hasRole('admin', 'hr', 'manager')
    const params: any = { page: page.value, page_size: pageSize.value }
    if (dateRange.value?.length === 2) {
      params.start_date = dateRange.value[0]
      params.end_date = dateRange.value[1]
    }
    if (searchStatus.value) params.status = searchStatus.value
    const res = isAdmin ? await getAttendanceRecords(params) : await getMyAttendance(params)
    records.value = res.data.items
    total.value = res.data.total
  } finally {
    loading.value = false
  }
}

async function handleCheckIn() {
  await checkIn()
  ElMessage.success('签到成功')
  loadToday()
  loadRecords()
}

async function handleCheckOut() {
  await checkOut()
  ElMessage.success('签退成功')
  loadToday()
  loadRecords()
}

onMounted(() => { loadToday(); loadRecords() })
</script>
