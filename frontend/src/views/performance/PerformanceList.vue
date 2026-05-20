<template>
  <div class="page-container">
    <div class="page-header">
      <h3>绩效管理</h3>
      <el-button type="primary" @click="openDialog()" v-if="authStore.hasRole('admin', 'hr', 'manager')">新建考核</el-button>
    </div>

    <div class="search-bar">
      <el-input v-model="searchPeriod" placeholder="考核周期 (如 2026-Q1)" style="width: 200px" />
      <el-button type="primary" @click="loadData">查询</el-button>
    </div>

    <el-table :data="records" stripe border v-loading="loading">
      <el-table-column prop="employee_name" label="员工" width="100" />
      <el-table-column prop="period" label="考核周期" width="100" />
      <el-table-column prop="work_score" label="工作业绩" width="90" />
      <el-table-column prop="attitude_score" label="工作态度" width="90" />
      <el-table-column prop="ability_score" label="专业能力" width="90" />
      <el-table-column prop="teamwork_score" label="团队协作" width="90" />
      <el-table-column prop="total_score" label="综合得分" width="90">
        <template #default="{ row }"><strong>{{ row.total_score }}</strong></template>
      </el-table-column>
      <el-table-column prop="level" label="等级" width="70">
        <template #default="{ row }">
          <el-tag :type="levelColor(row.level)" size="small">{{ row.level || '-' }}</el-tag>
        </template>
      </el-table-column>
      <el-table-column prop="reviewer_name" label="考核人" width="100" />
      <el-table-column label="操作" width="120" v-if="authStore.hasRole('admin', 'hr', 'manager')">
        <template #default="{ row }">
          <el-button link type="primary" @click="openDialog(row)">编辑</el-button>
        </template>
      </el-table-column>
    </el-table>

    <div class="pagination-wrapper">
      <el-pagination v-model:current-page="page" v-model:page-size="pageSize" :total="total" layout="total, prev, pager, next" @change="loadData" />
    </div>

    <el-dialog v-model="dialogVisible" :title="editId ? '编辑考核' : '新建考核'" width="500px">
      <el-form ref="formRef" :model="form" :rules="rules" label-width="80px">
        <el-form-item label="员工" prop="employee_id" v-if="!editId">
          <el-input-number v-model="form.employee_id" :min="1" />
        </el-form-item>
        <el-form-item label="考核周期" prop="period">
          <el-input v-model="form.period" placeholder="如 2026-Q1" />
        </el-form-item>
        <el-form-item label="工作业绩"><el-slider v-model="form.work_score" :max="100" show-input /></el-form-item>
        <el-form-item label="工作态度"><el-slider v-model="form.attitude_score" :max="100" show-input /></el-form-item>
        <el-form-item label="专业能力"><el-slider v-model="form.ability_score" :max="100" show-input /></el-form-item>
        <el-form-item label="团队协作"><el-slider v-model="form.teamwork_score" :max="100" show-input /></el-form-item>
        <el-form-item label="评语"><el-input v-model="form.comment" type="textarea" :rows="3" /></el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="dialogVisible = false">取消</el-button>
        <el-button type="primary" :loading="submitting" @click="handleSubmit">提交</el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { getPerformances, getMyPerformances, createPerformance, updatePerformance } from '@/api/performance'
import { useAuthStore } from '@/stores/auth'
import { ElMessage } from 'element-plus'
import type { FormInstance } from 'element-plus'

const authStore = useAuthStore()
const loading = ref(false)
const dialogVisible = ref(false)
const submitting = ref(false)
const editId = ref<number | null>(null)
const formRef = ref<FormInstance>()
const records = ref<any[]>([])
const total = ref(0)
const page = ref(1)
const pageSize = ref(20)
const searchPeriod = ref('')

const form = ref({ employee_id: 0, period: '', work_score: 80, attitude_score: 80, ability_score: 80, teamwork_score: 80, comment: '' })
const rules = {
  employee_id: [{ required: true, message: '请输入员工ID', trigger: 'blur' }],
  period: [{ required: true, message: '请输入考核周期', trigger: 'blur' }],
}

function levelColor(level: string | null) {
  const m: Record<string, string> = { S: 'danger', A: 'success', B: '', C: 'warning', D: 'info' }
  return m[level || ''] || ''
}

async function loadData() {
  loading.value = true
  try {
    const params: any = { page: page.value, page_size: pageSize.value }
    if (searchPeriod.value) params.period = searchPeriod.value
    const isAdmin = authStore.hasRole('admin', 'hr', 'manager')
    const res = isAdmin ? await getPerformances(params) : await getMyPerformances(params)
    records.value = res.data.items
    total.value = res.data.total
  } finally {
    loading.value = false
  }
}

function openDialog(row?: any) {
  if (row) {
    editId.value = row.id
    form.value = {
      employee_id: row.employee_id, period: row.period,
      work_score: row.work_score || 80, attitude_score: row.attitude_score || 80,
      ability_score: row.ability_score || 80, teamwork_score: row.teamwork_score || 80,
      comment: row.comment || '',
    }
  } else {
    editId.value = null
    form.value = { employee_id: 0, period: '', work_score: 80, attitude_score: 80, ability_score: 80, teamwork_score: 80, comment: '' }
  }
  dialogVisible.value = true
}

async function handleSubmit() {
  await formRef.value?.validate()
  submitting.value = true
  try {
    if (editId.value) {
      await updatePerformance(editId.value, form.value)
      ElMessage.success('更新成功')
    } else {
      await createPerformance(form.value)
      ElMessage.success('创建成功')
    }
    dialogVisible.value = false
    loadData()
  } finally {
    submitting.value = false
  }
}

onMounted(loadData)
</script>
