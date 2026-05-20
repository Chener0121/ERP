<template>
  <div class="page-container">
    <div class="page-header"><h3>个人中心</h3></div>
    <el-row :gutter="20">
      <el-col :span="12">
        <el-card shadow="hover">
          <template #header><span>基本信息</span></template>
          <el-descriptions :column="1" border v-if="authStore.user">
            <el-descriptions-item label="用户名">{{ authStore.user.username }}</el-descriptions-item>
            <el-descriptions-item label="姓名">{{ authStore.user.real_name || '-' }}</el-descriptions-item>
            <el-descriptions-item label="角色">
              <el-tag size="small">{{ roleMap[authStore.user.role] || authStore.user.role }}</el-tag>
            </el-descriptions-item>
          </el-descriptions>
        </el-card>
      </el-col>
      <el-col :span="12">
        <el-card shadow="hover">
          <template #header><span>修改密码</span></template>
          <el-form ref="formRef" :model="form" :rules="rules" label-width="80px">
            <el-form-item label="原密码" prop="old_password">
              <el-input v-model="form.old_password" type="password" show-password />
            </el-form-item>
            <el-form-item label="新密码" prop="new_password">
              <el-input v-model="form.new_password" type="password" show-password />
            </el-form-item>
            <el-form-item>
              <el-button type="primary" @click="handleChangePassword" :loading="loading">修改密码</el-button>
            </el-form-item>
          </el-form>
        </el-card>
      </el-col>
    </el-row>
  </div>
</template>

<script setup lang="ts">
import { ref } from 'vue'
import { useAuthStore } from '@/stores/auth'
import { changePassword } from '@/api/auth'
import { ElMessage } from 'element-plus'
import type { FormInstance } from 'element-plus'

const authStore = useAuthStore()
const formRef = ref<FormInstance>()
const loading = ref(false)
const form = ref({ old_password: '', new_password: '' })
const rules = {
  old_password: [{ required: true, message: '请输入原密码', trigger: 'blur' }],
  new_password: [{ required: true, min: 6, message: '密码至少6位', trigger: 'blur' }],
}
const roleMap: Record<string, string> = { admin: '管理员', hr: '人事', manager: '经理', employee: '员工' }

async function handleChangePassword() {
  await formRef.value?.validate()
  loading.value = true
  try {
    await changePassword(form.value)
    ElMessage.success('密码修改成功，请重新登录')
    authStore.logout()
  } finally {
    loading.value = false
  }
}
</script>
