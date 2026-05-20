<template>
  <div class="page-container">
    <div class="page-header">
      <h3>部门管理</h3>
      <el-button type="primary" @click="openDialog()">
        <el-icon><Plus /></el-icon> 添加部门
      </el-button>
    </div>
    <el-table :data="flatDepartments" row-key="id" border default-expand-all v-loading="loading"
      :tree-props="{ children: 'children', hasChildren: 'hasChildren' }">
      <el-table-column prop="name" label="部门名称" />
      <el-table-column prop="leader" label="负责人" width="120" />
      <el-table-column prop="phone" label="联系电话" width="140" />
      <el-table-column prop="sort_order" label="排序" width="80" />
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
          <el-popconfirm title="确定删除该部门？" @confirm="handleDelete(row.id)">
            <template #reference><el-button link type="danger">删除</el-button></template>
          </el-popconfirm>
        </template>
      </el-table-column>
    </el-table>

    <el-dialog v-model="dialogVisible" :title="editId ? '编辑部门' : '添加部门'" width="500px">
      <el-form ref="formRef" :model="form" :rules="rules" label-width="80px">
        <el-form-item label="部门名称" prop="name">
          <el-input v-model="form.name" />
        </el-form-item>
        <el-form-item label="上级部门">
          <el-tree-select v-model="form.parent_id" :data="treeData" check-strictly clearable placeholder="无 (顶级部门)" />
        </el-form-item>
        <el-form-item label="负责人">
          <el-input v-model="form.leader" />
        </el-form-item>
        <el-form-item label="联系电话">
          <el-input v-model="form.phone" />
        </el-form-item>
        <el-form-item label="排序">
          <el-input-number v-model="form.sort_order" :min="0" />
        </el-form-item>
        <el-form-item label="状态">
          <el-switch v-model="form.status" :active-value="1" :inactive-value="0" />
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="dialogVisible = false">取消</el-button>
        <el-button type="primary" :loading="submitting" @click="handleSubmit">确定</el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script setup lang="ts">
import { ref, computed, onMounted } from 'vue'
import { Plus } from '@element-plus/icons-vue'
import { getDepartmentTree, createDepartment, updateDepartment, deleteDepartment } from '@/api/department'
import { ElMessage } from 'element-plus'
import type { FormInstance } from 'element-plus'

const loading = ref(false)
const dialogVisible = ref(false)
const submitting = ref(false)
const editId = ref<number | null>(null)
const formRef = ref<FormInstance>()
const departments = ref<any[]>([])

const form = ref({ name: '', parent_id: null as number | null, leader: '', phone: '', sort_order: 0, status: 1 })
const rules = { name: [{ required: true, message: '请输入部门名称', trigger: 'blur' }] }

const flatDepartments = computed(() => departments.value)
const treeData = computed(() => departments.value.map((d: any) => ({ value: d.id, label: d.name, children: d.children?.map((c: any) => ({ value: c.id, label: c.name })) })))

async function loadData() {
  loading.value = true
  try {
    const res = await getDepartmentTree()
    departments.value = res.data
  } finally {
    loading.value = false
  }
}

function openDialog(row?: any) {
  if (row) {
    editId.value = row.id
    form.value = { name: row.name, parent_id: row.parent_id, leader: row.leader || '', phone: row.phone || '', sort_order: row.sort_order, status: row.status }
  } else {
    editId.value = null
    form.value = { name: '', parent_id: null, leader: '', phone: '', sort_order: 0, status: 1 }
  }
  dialogVisible.value = true
}

async function handleSubmit() {
  await formRef.value?.validate()
  submitting.value = true
  try {
    if (editId.value) {
      await updateDepartment(editId.value, form.value)
      ElMessage.success('更新成功')
    } else {
      await createDepartment(form.value)
      ElMessage.success('创建成功')
    }
    dialogVisible.value = false
    loadData()
  } finally {
    submitting.value = false
  }
}

async function handleDelete(id: number) {
  await deleteDepartment(id)
  ElMessage.success('删除成功')
  loadData()
}

onMounted(loadData)
</script>
