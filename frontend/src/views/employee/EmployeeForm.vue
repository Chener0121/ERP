<template>
  <div class="page-container">
    <div class="page-header">
      <h3>{{ isEdit ? '编辑员工' : '添加员工' }}</h3>
      <el-button @click="$router.back()">返回</el-button>
    </div>
    <el-form ref="formRef" :model="form" :rules="rules" label-width="100px" style="max-width: 800px">
      <el-divider content-position="left">基本信息</el-divider>
      <el-row :gutter="20">
        <el-col :span="12">
          <el-form-item label="工号" prop="emp_no">
            <el-input v-model="form.emp_no" :disabled="isEdit" />
          </el-form-item>
        </el-col>
        <el-col :span="12">
          <el-form-item label="姓名" prop="name">
            <el-input v-model="form.name" />
          </el-form-item>
        </el-col>
      </el-row>
      <el-row :gutter="20">
        <el-col :span="12">
          <el-form-item label="性别">
            <el-select v-model="form.gender" placeholder="请选择">
              <el-option label="男" value="male" />
              <el-option label="女" value="female" />
            </el-select>
          </el-form-item>
        </el-col>
        <el-col :span="12">
          <el-form-item label="出生日期">
            <el-date-picker v-model="form.birth_date" type="date" value-format="YYYY-MM-DD" />
          </el-form-item>
        </el-col>
      </el-row>
      <el-row :gutter="20">
        <el-col :span="12">
          <el-form-item label="手机号">
            <el-input v-model="form.phone" />
          </el-form-item>
        </el-col>
        <el-col :span="12">
          <el-form-item label="邮箱">
            <el-input v-model="form.email" />
          </el-form-item>
        </el-col>
      </el-row>

      <el-divider content-position="left">工作信息</el-divider>
      <el-row :gutter="20">
        <el-col :span="12">
          <el-form-item label="部门" prop="department_id">
            <el-select v-model="form.department_id" placeholder="请选择部门">
              <el-option v-for="d in departments" :key="d.id" :label="d.name" :value="d.id" />
            </el-select>
          </el-form-item>
        </el-col>
        <el-col :span="12">
          <el-form-item label="岗位">
            <el-select v-model="form.position_id" placeholder="请选择岗位">
              <el-option v-for="p in positions" :key="p.id" :label="p.name" :value="p.id" />
            </el-select>
          </el-form-item>
        </el-col>
      </el-row>
      <el-row :gutter="20">
        <el-col :span="12">
          <el-form-item label="入职日期" prop="hire_date">
            <el-date-picker v-model="form.hire_date" type="date" value-format="YYYY-MM-DD" />
          </el-form-item>
        </el-col>
        <el-col :span="12">
          <el-form-item label="学历">
            <el-select v-model="form.education" placeholder="请选择">
              <el-option label="高中" value="high_school" />
              <el-option label="大专" value="college" />
              <el-option label="本科" value="bachelor" />
              <el-option label="硕士" value="master" />
              <el-option label="博士" value="phd" />
            </el-select>
          </el-form-item>
        </el-col>
      </el-row>

      <el-divider content-position="left">其他信息</el-divider>
      <el-form-item label="住址">
        <el-input v-model="form.address" type="textarea" :rows="2" />
      </el-form-item>
      <el-form-item label="紧急联系人">
        <el-row :gutter="10">
          <el-col :span="12"><el-input v-model="form.emergency_contact" placeholder="姓名" /></el-col>
          <el-col :span="12"><el-input v-model="form.emergency_phone" placeholder="电话" /></el-col>
        </el-row>
      </el-form-item>
      <el-form-item label="备注">
        <el-input v-model="form.remark" type="textarea" :rows="3" />
      </el-form-item>
      <el-form-item>
        <el-button type="primary" :loading="submitting" @click="handleSubmit">提交</el-button>
        <el-button @click="$router.back()">取消</el-button>
      </el-form-item>
    </el-form>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted, computed } from 'vue'
import { useRoute } from 'vue-router'
import { getEmployee, createEmployee, updateEmployee } from '@/api/employee'
import { getDepartmentTree } from '@/api/department'
import { getPositions } from '@/api/position'
import { ElMessage } from 'element-plus'
import type { FormInstance } from 'element-plus'
import router from '@/router'

const route = useRoute()
const formRef = ref<FormInstance>()
const submitting = ref(false)
const isEdit = computed(() => !!route.params.id)
const departments = ref<any[]>([])
const positions = ref<any[]>([])

const form = ref({
  emp_no: '', name: '', gender: null as string | null, birth_date: null as string | null,
  phone: '', email: '', address: '', department_id: null as number | null,
  position_id: null as number | null, hire_date: '', education: null as string | null,
  emergency_contact: '', emergency_phone: '', remark: '', status: 'active',
})

const rules = {
  emp_no: [{ required: true, message: '请输入工号', trigger: 'blur' }],
  name: [{ required: true, message: '请输入姓名', trigger: 'blur' }],
  hire_date: [{ required: true, message: '请选择入职日期', trigger: 'change' }],
}

async function handleSubmit() {
  await formRef.value?.validate()
  submitting.value = true
  try {
    if (isEdit.value) {
      await updateEmployee(Number(route.params.id), form.value)
      ElMessage.success('更新成功')
    } else {
      await createEmployee(form.value)
      ElMessage.success('创建成功')
    }
    router.push('/employees')
  } finally {
    submitting.value = false
  }
}

onMounted(async () => {
  try {
    const deptRes = await getDepartmentTree()
    const flatDepts: any[] = []
    const flatten = (items: any[]) => items.forEach((d) => { flatDepts.push(d); if (d.children) flatten(d.children) })
    flatten(deptRes.data)
    departments.value = flatDepts

    const posRes = await getPositions({ page: 1, page_size: 100 })
    positions.value = posRes.data.items
  } catch {}

  if (isEdit.value) {
    const res = await getEmployee(Number(route.params.id))
    Object.assign(form.value, res.data)
  }
})
</script>
