<template>
  <div class="page-container">
    <div class="page-header">
      <h3>员工管理</h3>
      <el-button type="primary" @click="$router.push('/employees/add')" v-if="authStore.hasRole('admin', 'hr')">
        <el-icon><Plus /></el-icon> 添加员工
      </el-button>
    </div>

    <div class="search-bar">
      <el-input v-model="search.name" placeholder="姓名" clearable style="width: 150px" />
      <el-input v-model="search.emp_no" placeholder="工号" clearable style="width: 150px" />
      <el-select v-model="search.department_id" placeholder="部门" clearable style="width: 150px">
        <el-option v-for="d in departments" :key="d.id" :label="d.name" :value="d.id" />
      </el-select>
      <el-select v-model="search.status" placeholder="状态" clearable style="width: 120px">
        <el-option label="在职" value="active" />
        <el-option label="停用" value="inactive" />
        <el-option label="离职" value="resigned" />
      </el-select>
      <el-button type="primary" @click="loadData">搜索</el-button>
      <el-button @click="resetSearch">重置</el-button>
    </div>

    <el-table :data="tableData" stripe border v-loading="loading">
      <el-table-column prop="emp_no" label="工号" width="100" />
      <el-table-column label="姓名" width="120">
        <template #default="{ row }">
          <el-link type="primary" @click="$router.push(`/employees/${row.id}`)">{{ row.name }}</el-link>
        </template>
      </el-table-column>
      <el-table-column prop="gender" label="性别" width="80">
        <template #default="{ row }">{{ row.gender === 'male' ? '男' : row.gender === 'female' ? '女' : '-' }}</template>
      </el-table-column>
      <el-table-column prop="department_name" label="部门" width="120" />
      <el-table-column prop="position_name" label="岗位" width="120" />
      <el-table-column prop="phone" label="手机号" width="130" />
      <el-table-column prop="hire_date" label="入职日期" width="120" />
      <el-table-column prop="status" label="状态" width="80">
        <template #default="{ row }">
          <el-tag :type="row.status === 'active' ? 'success' : row.status === 'inactive' ? 'warning' : 'danger'" size="small">
            {{ row.status === 'active' ? '在职' : row.status === 'inactive' ? '停用' : '离职' }}
          </el-tag>
        </template>
      </el-table-column>
      <el-table-column label="操作" width="200" fixed="right">
        <template #default="{ row }">
          <el-button link type="primary" @click="$router.push(`/employees/${row.id}`)">查看</el-button>
          <el-button link type="primary" @click="$router.push(`/employees/edit/${row.id}`)" v-if="authStore.hasRole('admin', 'hr')">编辑</el-button>
          <el-popconfirm title="确定删除该员工？" @confirm="handleDelete(row.id)" v-if="authStore.hasRole('admin')">
            <template #reference>
              <el-button link type="danger">删除</el-button>
            </template>
          </el-popconfirm>
        </template>
      </el-table-column>
    </el-table>

    <div class="pagination-wrapper">
      <el-pagination
        v-model:current-page="page"
        v-model:page-size="pageSize"
        :total="total"
        :page-sizes="[10, 20, 50]"
        layout="total, sizes, prev, pager, next"
        @change="loadData"
      />
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { Plus } from '@element-plus/icons-vue'
import { getEmployees, deleteEmployee } from '@/api/employee'
import { getDepartmentTree } from '@/api/department'
import { useAuthStore } from '@/stores/auth'
import { ElMessage } from 'element-plus'
import type { Employee, Department } from '@/types'

const authStore = useAuthStore()
const loading = ref(false)
const tableData = ref<Employee[]>([])
const departments = ref<Department[]>([])
const total = ref(0)
const page = ref(1)
const pageSize = ref(20)

const search = ref({ name: '', emp_no: '', department_id: null as number | null, status: '' })

async function loadData() {
  loading.value = true
  try {
    const params: any = { page: page.value, page_size: pageSize.value }
    if (search.value.name) params.name = search.value.name
    if (search.value.emp_no) params.emp_no = search.value.emp_no
    if (search.value.department_id) params.department_id = search.value.department_id
    if (search.value.status) params.status = search.value.status
    const res = await getEmployees(params)
    tableData.value = res.data.items
    total.value = res.data.total
  } finally {
    loading.value = false
  }
}

function resetSearch() {
  search.value = { name: '', emp_no: '', department_id: null, status: '' }
  page.value = 1
  loadData()
}

async function handleDelete(id: number) {
  await deleteEmployee(id)
  ElMessage.success('删除成功')
  loadData()
}

onMounted(async () => {
  loadData()
  try {
    const res = await getDepartmentTree()
    const flatDepts: Department[] = []
    const flatten = (items: Department[]) => items.forEach((d) => { flatDepts.push(d); if (d.children) flatten(d.children) })
    flatten(res.data)
    departments.value = flatDepts
  } catch {}
})
</script>
