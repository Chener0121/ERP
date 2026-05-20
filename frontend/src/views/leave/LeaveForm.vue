<template>
  <div class="page-container">
    <div class="page-header">
      <h3>申请请假</h3>
      <el-button @click="$router.back()">返回</el-button>
    </div>
    <el-form ref="formRef" :model="form" :rules="rules" label-width="100px" style="max-width: 600px">
      <el-form-item label="请假类型" prop="leave_type">
        <el-select v-model="form.leave_type">
          <el-option label="年假" value="annual" />
          <el-option label="病假" value="sick" />
          <el-option label="事假" value="personal" />
          <el-option label="产假" value="maternity" />
          <el-option label="其他" value="other" />
        </el-select>
      </el-form-item>
      <el-form-item label="开始日期" prop="start_date">
        <el-date-picker v-model="form.start_date" type="date" value-format="YYYY-MM-DD" />
      </el-form-item>
      <el-form-item label="结束日期" prop="end_date">
        <el-date-picker v-model="form.end_date" type="date" value-format="YYYY-MM-DD" />
      </el-form-item>
      <el-form-item label="请假天数" prop="days">
        <el-input-number v-model="form.days" :min="0.5" :step="0.5" />
      </el-form-item>
      <el-form-item label="请假原因">
        <el-input v-model="form.reason" type="textarea" :rows="4" />
      </el-form-item>
      <el-form-item>
        <el-button type="primary" :loading="submitting" @click="handleSubmit">提交</el-button>
        <el-button @click="$router.back()">取消</el-button>
      </el-form-item>
    </el-form>
  </div>
</template>

<script setup lang="ts">
import { ref } from 'vue'
import { createLeave } from '@/api/leave'
import { ElMessage } from 'element-plus'
import type { FormInstance } from 'element-plus'
import router from '@/router'

const formRef = ref<FormInstance>()
const submitting = ref(false)
const form = ref({ leave_type: '', start_date: '', end_date: '', days: 1, reason: '' })
const rules = {
  leave_type: [{ required: true, message: '请选择请假类型', trigger: 'change' }],
  start_date: [{ required: true, message: '请选择开始日期', trigger: 'change' }],
  end_date: [{ required: true, message: '请选择结束日期', trigger: 'change' }],
  days: [{ required: true, message: '请输入天数', trigger: 'blur' }],
}

async function handleSubmit() {
  await formRef.value?.validate()
  submitting.value = true
  try {
    await createLeave(form.value)
    ElMessage.success('申请成功')
    router.push('/leaves')
  } finally {
    submitting.value = false
  }
}
</script>
