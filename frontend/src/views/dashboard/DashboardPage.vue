<template>
  <div>
    <el-row :gutter="20" class="stat-cards">
      <el-col :span="6" v-for="card in statCards" :key="card.title">
        <el-card shadow="hover" class="stat-card">
          <div class="stat-card-content">
            <div>
              <div class="stat-value">{{ card.value }}</div>
              <div class="stat-title">{{ card.title }}</div>
            </div>
            <el-icon :size="48" :style="{ color: card.color }">
              <component :is="card.icon" />
            </el-icon>
          </div>
        </el-card>
      </el-col>
    </el-row>

    <el-row :gutter="20" style="margin-top: 20px">
      <el-col :span="12">
        <el-card shadow="hover">
          <template #header><span>部门人员分布</span></template>
          <div ref="deptChartRef" style="height: 350px"></div>
        </el-card>
      </el-col>
      <el-col :span="12">
        <el-card shadow="hover">
          <template #header><span>考勤统计</span></template>
          <div ref="attendChartRef" style="height: 350px"></div>
        </el-card>
      </el-col>
    </el-row>

    <el-row :gutter="20" style="margin-top: 20px">
      <el-col :span="12">
        <el-card shadow="hover">
          <template #header><span>最近入职员工</span></template>
          <el-table :data="recentEmployees" stripe size="small">
            <el-table-column prop="name" label="姓名" />
            <el-table-column prop="emp_no" label="工号" />
            <el-table-column prop="hire_date" label="入职日期" />
          </el-table>
        </el-card>
      </el-col>
      <el-col :span="12">
        <el-card shadow="hover">
          <template #header><span>待审批请假</span></template>
          <el-table :data="recentLeaves" stripe size="small">
            <el-table-column prop="employee_name" label="申请人" />
            <el-table-column prop="leave_type" label="类型">
              <template #default="{ row }">{{ leaveTypeMap[row.leave_type] || row.leave_type }}</template>
            </el-table-column>
            <el-table-column prop="status" label="状态">
              <template #default="{ row }">
                <el-tag :type="row.status === 'pending' ? 'warning' : row.status === 'approved' ? 'success' : 'danger'" size="small">
                  {{ statusMap[row.status] || row.status }}
                </el-tag>
              </template>
            </el-table-column>
          </el-table>
        </el-card>
      </el-col>
    </el-row>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { User, UserFilled, Sunny, Van } from '@element-plus/icons-vue'
import * as echarts from 'echarts'
import { getDashboardStats, getDepartmentDistribution, getAttendanceSummary, getRecentActivities } from '@/api/dashboard'

const deptChartRef = ref<HTMLElement>()
const attendChartRef = ref<HTMLElement>()

const leaveTypeMap: Record<string, string> = { annual: '年假', sick: '病假', personal: '事假', maternity: '产假', other: '其他' }
const statusMap: Record<string, string> = { pending: '待审批', approved: '已通过', rejected: '已驳回' }

const statCards = ref([
  { title: '员工总数', value: 0, icon: 'User', color: '#409eff' },
  { title: '在职人数', value: 0, icon: 'UserFilled', color: '#67c23a' },
  { title: '本月新入职', value: 0, icon: 'Sunny', color: '#e6a23c' },
  { title: '待审批请假', value: 0, icon: 'Van', color: '#f56c6c' },
])

const recentEmployees = ref<any[]>([])
const recentLeaves = ref<any[]>([])

onMounted(async () => {
  try {
    const [statsRes, deptRes, attendRes, recentRes] = await Promise.all([
      getDashboardStats(),
      getDepartmentDistribution(),
      getAttendanceSummary(),
      getRecentActivities(),
    ])

    const s = statsRes.data
    statCards.value[0].value = s.total_employees
    statCards.value[1].value = s.active_employees
    statCards.value[2].value = s.new_hires_this_month
    statCards.value[3].value = s.pending_leaves

    // 部门分布饼图
    if (deptChartRef.value) {
      const chart = echarts.init(deptChartRef.value)
      chart.setOption({
        tooltip: { trigger: 'item' },
        series: [{
          type: 'pie',
          radius: ['40%', '70%'],
          data: deptRes.data,
          emphasis: { itemStyle: { shadowBlur: 10, shadowColor: 'rgba(0,0,0,0.5)' } },
        }],
      })
    }

    // 考勤统计柱状图
    if (attendChartRef.value) {
      const attendData = attendRes.data
      const chart = echarts.init(attendChartRef.value)
      chart.setOption({
        tooltip: { trigger: 'axis' },
        xAxis: { type: 'category', data: ['正常', '迟到', '早退', '缺勤', '请假'] },
        yAxis: { type: 'value' },
        series: [{
          type: 'bar',
          data: [attendData.normal || 0, attendData.late || 0, attendData.early || 0, attendData.absent || 0, attendData.leave || 0],
          itemStyle: { color: '#409eff' },
        }],
      })
    }

    recentEmployees.value = recentRes.data.recent_employees || []
    recentLeaves.value = (recentRes.data.recent_leaves || []).filter((l: any) => l.status === 'pending')
  } catch (e) {
    console.error(e)
  }
})
</script>

<style scoped>
.stat-card-content {
  display: flex;
  justify-content: space-between;
  align-items: center;
}
.stat-value {
  font-size: 32px;
  font-weight: 700;
  color: #303133;
}
.stat-title {
  font-size: 14px;
  color: #909399;
  margin-top: 4px;
}
</style>
