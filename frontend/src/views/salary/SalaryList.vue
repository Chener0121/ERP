<template>
  <div class="page-container">
    <div class="page-header">
      <h3>薪资管理</h3>
      <div>
        <el-button type="primary" @click="generateDialogVisible = true" v-if="authStore.hasRole('admin', 'hr')">生成月度薪资</el-button>
      </div>
    </div>

    <div class="search-bar">
      <el-input v-model="searchYearMonth" placeholder="年月 (如 2026-05)" style="width: 160px" />
      <el-button type="primary" @click="loadData">查询</el-button>
    </div>

    <el-table :data="salaries" stripe border v-loading="loading">
      <el-table-column prop="employee_name" label="员工" width="100" />
      <el-table-column prop="year_month" label="年月" width="90" />
      <el-table-column prop="base_salary" label="基本工资" width="100" />
      <el-table-column prop="position_allowance" label="岗位津贴" width="100" />
      <el-table-column prop="meal_allowance" label="餐补" width="80" />
      <el-table-column prop="bonus" label="奖金" width="80" />
      <el-table-column prop="gross_salary" label="应发工资" width="100">
        <template #default="{ row }"><strong>{{ row.gross_salary }}</strong></template>
      </el-table-column>
      <el-table-column prop="insurance" label="社保" width="80" />
      <el-table-column prop="tax" label="个税" width="80" />
      <el-table-column prop="net_salary" label="实发工资" width="100">
        <template #default="{ row }"><strong style="color: #67c23a">{{ row.net_salary }}</strong></template>
      </el-table-column>
      <el-table-column label="状态" width="80">
        <template #default="{ row }">
          <el-tag :type="row.status === 'draft' ? 'info' : row.status === 'confirmed' ? 'success' : 'primary'" size="small">
            {{ salaryStatusMap[row.status] || row.status }}
          </el-tag>
        </template>
      </el-table-column>
      <el-table-column label="操作" width="150" v-if="authStore.hasRole('admin', 'hr')">
        <template #default="{ row }">
          <el-button link type="primary" @click="openEditDialog(row)">编辑</el-button>
          <el-button link type="success" @click="handleConfirm(row.id)" v-if="row.status === 'draft'">确认</el-button>
        </template>
      </el-table-column>
    </el-table>

    <div class="pagination-wrapper">
      <el-pagination v-model:current-page="page" v-model:page-size="pageSize" :total="total" layout="total, prev, pager, next" @change="loadData" />
    </div>

    <!-- 生成薪资对话框 -->
    <el-dialog v-model="generateDialogVisible" title="生成月度薪资" width="400px">
      <el-form label-width="80px">
        <el-form-item label="年月">
          <el-input v-model="generateYearMonth" placeholder="如 2026-05" />
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="generateDialogVisible = false">取消</el-button>
        <el-button type="primary" :loading="generating" @click="handleGenerate">生成</el-button>
      </template>
    </el-dialog>

    <!-- 编辑薪资对话框 -->
    <el-dialog v-model="editDialogVisible" title="编辑薪资" width="600px">
      <el-form :model="editForm" label-width="80px">
        <el-form-item label="基本工资"><el-input-number v-model="editForm.base_salary" :precision="2" /></el-form-item>
        <el-form-item label="岗位津贴"><el-input-number v-model="editForm.position_allowance" :precision="2" /></el-form-item>
        <el-form-item label="餐补"><el-input-number v-model="editForm.meal_allowance" :precision="2" /></el-form-item>
        <el-form-item label="交通补贴"><el-input-number v-model="editForm.transport_allowance" :precision="2" /></el-form-item>
        <el-form-item label="加班费"><el-input-number v-model="editForm.overtime_pay" :precision="2" /></el-form-item>
        <el-form-item label="奖金"><el-input-number v-model="editForm.bonus" :precision="2" /></el-form-item>
        <el-form-item label="缺勤扣款"><el-input-number v-model="editForm.absence_deduction" :precision="2" /></el-form-item>
        <el-form-item label="社保"><el-input-number v-model="editForm.insurance" :precision="2" /></el-form-item>
        <el-form-item label="个税"><el-input-number v-model="editForm.tax" :precision="2" /></el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="editDialogVisible = false">取消</el-button>
        <el-button type="primary" :loading="saving" @click="handleSave">保存</el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { getSalaries, getMySalaries, generateSalaries, updateSalary, confirmSalary } from '@/api/salary'
import { useAuthStore } from '@/stores/auth'
import { ElMessage } from 'element-plus'

const authStore = useAuthStore()
const loading = ref(false)
const salaries = ref<any[]>([])
const total = ref(0)
const page = ref(1)
const pageSize = ref(20)
const searchYearMonth = ref('')

const generateDialogVisible = ref(false)
const generateYearMonth = ref('')
const generating = ref(false)

const editDialogVisible = ref(false)
const editId = ref(0)
const editForm = ref<any>({})
const saving = ref(false)

const salaryStatusMap: Record<string, string> = { draft: '草稿', confirmed: '已确认', paid: '已发放' }

async function loadData() {
  loading.value = true
  try {
    const params: any = { page: page.value, page_size: pageSize.value }
    if (searchYearMonth.value) params.year_month = searchYearMonth.value
    const isAdmin = authStore.hasRole('admin', 'hr')
    const res = isAdmin ? await getSalaries(params) : await getMySalaries(params)
    salaries.value = res.data.items
    total.value = res.data.total
  } finally {
    loading.value = false
  }
}

async function handleGenerate() {
  if (!generateYearMonth.value) return ElMessage.warning('请输入年月')
  generating.value = true
  try {
    const res = await generateSalaries({ year_month: generateYearMonth.value })
    ElMessage.success(res.data.message)
    generateDialogVisible.value = false
    loadData()
  } finally {
    generating.value = false
  }
}

function openEditDialog(row: any) {
  editId.value = row.id
  editForm.value = {
    base_salary: row.base_salary, position_allowance: row.position_allowance,
    meal_allowance: row.meal_allowance, transport_allowance: row.transport_allowance,
    overtime_pay: row.overtime_pay, bonus: row.bonus,
    absence_deduction: row.absence_deduction, insurance: row.insurance, tax: row.tax,
  }
  editDialogVisible.value = true
}

async function handleSave() {
  saving.value = true
  try {
    await updateSalary(editId.value, editForm.value)
    ElMessage.success('保存成功')
    editDialogVisible.value = false
    loadData()
  } finally {
    saving.value = false
  }
}

async function handleConfirm(id: number) {
  await confirmSalary(id)
  ElMessage.success('已确认')
  loadData()
}

onMounted(loadData)
</script>
