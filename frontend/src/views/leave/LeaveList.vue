<template>
  <div class="page-container">
    <div class="page-header">
      <h3>请假管理</h3>
      <el-button type="primary" @click="$router.push('/leaves/apply')">申请请假</el-button>
    </div>

    <el-tabs v-model="activeTab" @tab-change="loadData">
      <el-tab-pane label="全部" name="all" />
      <el-tab-pane label="待审批" name="pending" />
      <el-tab-pane label="已通过" name="approved" />
      <el-tab-pane label="已驳回" name="rejected" />
      <el-tab-pane label="我的请假" name="my" v-if="true" />
    </el-tabs>

    <el-table :data="leaves" stripe border v-loading="loading">
      <el-table-column prop="employee_name" label="申请人" width="100" />
      <el-table-column label="请假类型" width="100">
        <template #default="{ row }">{{ leaveTypeMap[row.leave_type] || row.leave_type }}</template>
      </el-table-column>
      <el-table-column prop="start_date" label="开始日期" width="120" />
      <el-table-column prop="end_date" label="结束日期" width="120" />
      <el-table-column prop="days" label="天数" width="80" />
      <el-table-column prop="reason" label="原因" />
      <el-table-column label="状态" width="100">
        <template #default="{ row }">
          <el-tag :type="row.status === 'pending' ? 'warning' : row.status === 'approved' ? 'success' : 'danger'" size="small">
            {{ statusMap[row.status] || row.status }}
          </el-tag>
        </template>
      </el-table-column>
      <el-table-column label="操作" width="200" v-if="authStore.hasRole('admin', 'hr', 'manager')">
        <template #default="{ row }">
          <template v-if="row.status === 'pending'">
            <el-button link type="success" @click="handleApprove(row.id)">通过</el-button>
            <el-button link type="danger" @click="handleReject(row.id)">驳回</el-button>
          </template>
        </template>
      </el-table-column>
    </el-table>

    <div class="pagination-wrapper">
      <el-pagination v-model:current-page="page" v-model:page-size="pageSize" :total="total" layout="total, prev, pager, next" @change="loadData" />
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { getLeaves, getMyLeaves, approveLeave, rejectLeave } from '@/api/leave'
import { useAuthStore } from '@/stores/auth'
import { ElMessage } from 'element-plus'

const authStore = useAuthStore()
const loading = ref(false)
const leaves = ref<any[]>([])
const total = ref(0)
const page = ref(1)
const pageSize = ref(20)
const activeTab = ref('all')

const leaveTypeMap: Record<string, string> = { annual: '年假', sick: '病假', personal: '事假', maternity: '产假', other: '其他' }
const statusMap: Record<string, string> = { pending: '待审批', approved: '已通过', rejected: '已驳回' }

async function loadData() {
  loading.value = true
  try {
    const params: any = { page: page.value, page_size: pageSize.value }
    if (activeTab.value !== 'all' && activeTab.value !== 'my') params.status = activeTab.value
    const res = activeTab.value === 'my' ? await getMyLeaves(params) : await getLeaves(params)
    leaves.value = res.data.items
    total.value = res.data.total
  } finally {
    loading.value = false
  }
}

async function handleApprove(id: number) {
  await approveLeave(id)
  ElMessage.success('已通过')
  loadData()
}

async function handleReject(id: number) {
  await rejectLeave(id)
  ElMessage.success('已驳回')
  loadData()
}

onMounted(loadData)
</script>
