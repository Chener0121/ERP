<template>
  <div class="page-container">
    <div class="page-header">
      <h3>岗位管理</h3>
      <el-button type="primary" @click="openDialog()">
        <el-icon><Plus /></el-icon> 添加岗位
      </el-button>
    </div>
    <el-table :data="tableData" stripe border v-loading="loading">
      <el-table-column prop="code" label="岗位编码" width="120" />
      <el-table-column prop="name" label="岗位名称" width="150" />
      <el-table-column prop="department_name" label="所属部门" width="150" />
      <el-table-column prop="level" label="岗位级别" width="100" />
      <el-table-column prop="description" label="描述" />
      <el-table-column prop="status" label="状态" width="80">
        <template #default="{ row }">
          <el-tag :type="row.status === 1 ? 'success' : 'danger'" size="small">
            {{ row.status === 1 ? '启用' : '停用' }}
          </el-tag>
        </template>
      </el-table-column>
      <el-table-column label="操作" width="200">
        <template #default="{ row }">
          <el-button link type="primary" @click="openDialog(row)">编辑</el-button>
          <el-popconfirm title="确定删除该岗位？" @confirm="handleDelete(row.id)">
            <template #reference><el-button link type="danger">删除</el-button></template>
          </el-popconfirm>
        </template>
      </el-table-column>
    </el-table>

    <div class="pagination-wrapper">
      <el-pagination v-model:current-page="page" v-model:page-size="pageSize" :total="total" layout="total, sizes, prev, pager, next" @change="loadData" />
    </div>

    <el-dialog v-model="dialogVisible" :title="editId ? '编辑岗位' : '添加岗位'" width="500px">
      <el-form ref="formRef" :model="form" :rules="rules" label-width="80px">
        <el-form-item label="岗位名称" prop="name"><el-input v-model="form.name" /></el-form-item>
        <el-form-item label="岗位编码"><el-input v-model="form.code" /></el-form-item>
        <el-form-item label="所属部门">
          <el-select v-model="form.department_id" clearable placeholder="请选择">
            <el-option v-for="d in departments" :key="d.id" :label="d.name" :value="d.id" />
          </el-select>
        </el-form-item>
        <el-form-item label="岗位级别"><el-input-number v-model="form.level" :min="1" /></el-form-item>
        <el-form-item label="描述"><el-input v-model="form.description" type="textarea" :rows="3" /></el-form-item>
        <el-form-item label="状态"><el-switch v-model="form.status" :active-value="1" :inactive-value="0" /></el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="dialogVisible = false">取消</el-button>
        <el-button type="primary" :loading="submitting" @click="handleSubmit">确定</el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { Plus } from '@element-plus/icons-vue'
import { getPositions, createPosition, updatePosition, deletePosition } from '@/api/position'
import { getDepartmentTree } from '@/api/department'
import { ElMessage } from 'element-plus'
import type { FormInstance } from 'element-plus'

const loading = ref(false)
const dialogVisible = ref(false)
const submitting = ref(false)
const editId = ref<number | null>(null)
const formRef = ref<FormInstance>()
const tableData = ref<any[]>([])
const departments = ref<any[]>([])
const total = ref(0)
const page = ref(1)
const pageSize = ref(20)

const form = ref({ name: '', code: '', department_id: null as number | null, level: 1, description: '', status: 1 })
const rules = { name: [{ required: true, message: '请输入岗位名称', trigger: 'blur' }] }

async function loadData() {
  loading.value = true
  try {
    const res = await getPositions({ page: page.value, page_size: pageSize.value })
    tableData.value = res.data.items
    total.value = res.data.total
  } finally {
    loading.value = false
  }
}

function openDialog(row?: any) {
  if (row) {
    editId.value = row.id
    form.value = { name: row.name, code: row.code || '', department_id: row.department_id, level: row.level, description: row.description || '', status: row.status }
  } else {
    editId.value = null
    form.value = { name: '', code: '', department_id: null, level: 1, description: '', status: 1 }
  }
  dialogVisible.value = true
}

async function handleSubmit() {
  await formRef.value?.validate()
  submitting.value = true
  try {
    if (editId.value) {
      await updatePosition(editId.value, form.value)
      ElMessage.success('更新成功')
    } else {
      await createPosition(form.value)
      ElMessage.success('创建成功')
    }
    dialogVisible.value = false
    loadData()
  } finally {
    submitting.value = false
  }
}

async function handleDelete(id: number) {
  await deletePosition(id)
  ElMessage.success('删除成功')
  loadData()
}

onMounted(async () => {
  loadData()
  try {
    const res = await getDepartmentTree()
    const flatDepts: any[] = []
    const flatten = (items: any[]) => items.forEach((d) => { flatDepts.push(d); if (d.children) flatten(d.children) })
    flatten(res.data)
    departments.value = flatDepts
  } catch {}
})
</script>
