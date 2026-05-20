<template>
  <div class="page-container" v-loading="loading">
    <div class="page-header">
      <h3>员工详情</h3>
      <el-button @click="$router.back()">返回</el-button>
    </div>
    <el-descriptions :column="3" border v-if="employee">
      <el-descriptions-item label="工号">{{ employee.emp_no }}</el-descriptions-item>
      <el-descriptions-item label="姓名">{{ employee.name }}</el-descriptions-item>
      <el-descriptions-item label="性别">{{ employee.gender === 'male' ? '男' : employee.gender === 'female' ? '女' : '-' }}</el-descriptions-item>
      <el-descriptions-item label="出生日期">{{ employee.birth_date || '-' }}</el-descriptions-item>
      <el-descriptions-item label="手机号">{{ employee.phone || '-' }}</el-descriptions-item>
      <el-descriptions-item label="邮箱">{{ employee.email || '-' }}</el-descriptions-item>
      <el-descriptions-item label="部门">{{ employee.department_name || '-' }}</el-descriptions-item>
      <el-descriptions-item label="岗位">{{ employee.position_name || '-' }}</el-descriptions-item>
      <el-descriptions-item label="入职日期">{{ employee.hire_date }}</el-descriptions-item>
      <el-descriptions-item label="状态">
        <el-tag :type="employee.status === 'active' ? 'success' : employee.status === 'inactive' ? 'warning' : 'danger'" size="small">
          {{ employee.status === 'active' ? '在职' : employee.status === 'inactive' ? '停用' : '离职' }}
        </el-tag>
      </el-descriptions-item>
      <el-descriptions-item label="学历">{{ educationMap[employee.education || ''] || '-' }}</el-descriptions-item>
      <el-descriptions-item label="离职日期">{{ employee.leave_date || '-' }}</el-descriptions-item>
      <el-descriptions-item label="住址" :span="3">{{ employee.address || '-' }}</el-descriptions-item>
      <el-descriptions-item label="紧急联系人">{{ employee.emergency_contact || '-' }}</el-descriptions-item>
      <el-descriptions-item label="紧急联系电话">{{ employee.emergency_phone || '-' }}</el-descriptions-item>
      <el-descriptions-item label="备注">{{ employee.remark || '-' }}</el-descriptions-item>
    </el-descriptions>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { useRoute } from 'vue-router'
import { getEmployee } from '@/api/employee'
import type { Employee } from '@/types'

const route = useRoute()
const loading = ref(false)
const employee = ref<Employee | null>(null)

const educationMap: Record<string, string> = {
  high_school: '高中', college: '大专', bachelor: '本科', master: '硕士', phd: '博士',
}

onMounted(async () => {
  loading.value = true
  try {
    const res = await getEmployee(Number(route.params.id))
    employee.value = res.data
  } finally {
    loading.value = false
  }
})
</script>
