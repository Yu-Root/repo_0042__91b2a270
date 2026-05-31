<template>
  <div class="dashboard">
    <el-row :gutter="20">
      <el-col :span="6" v-for="stat in topStats" :key="stat.title">
        <el-card class="stat-card" :body-style="{ padding: '20px' }">
          <div class="stat-content">
            <div class="stat-icon" :style="{ backgroundColor: stat.color }">
              <el-icon size="24" color="#fff">
                <component :is="stat.icon" />
              </el-icon>
            </div>
            <div class="stat-info">
              <div class="stat-title">{{ stat.title }}</div>
              <div class="stat-value">{{ stat.value }}</div>
            </div>
          </div>
        </el-card>
      </el-col>
    </el-row>

    <el-row :gutter="20" class="mt-20">
      <el-col :span="12">
        <el-card>
          <template #header>
            <span>项目状态分布</span>
          </template>
          <v-chart class="chart" :option="statusChartOption" autoresize />
        </el-card>
      </el-col>
      <el-col :span="12">
        <el-card>
          <template #header>
            <span>月度趋势</span>
          </template>
          <v-chart class="chart" :option="trendChartOption" autoresize />
        </el-card>
      </el-col>
    </el-row>

    <el-row :gutter="20" class="mt-20">
      <el-col :span="12">
        <el-card>
          <template #header>
            <span>即将到期任务</span>
          </template>
          <el-table :data="upcomingTasks.deadlines" size="small">
            <el-table-column prop="project_name" label="项目" />
            <el-table-column prop="title" label="任务" />
            <el-table-column prop="planned_date" label="计划日期" width="100" />
            <el-table-column prop="days_remaining" label="剩余天数" width="80">
              <template #default="{ row }">
                <el-tag :type="row.days_remaining <= 3 ? 'danger' : 'warning'" size="small">
                  {{ row.days_remaining }}天
                </el-tag>
              </template>
            </el-table-column>
          </el-table>
        </el-card>
      </el-col>
      <el-col :span="12">
        <el-card>
          <template #header>
            <span>近期投标</span>
          </template>
          <el-table :data="upcomingTasks.biddings" size="small">
            <el-table-column prop="project_name" label="项目" />
            <el-table-column prop="task_name" label="任务" />
            <el-table-column prop="deadline" label="截止时间" width="140">
              <template #default="{ row }">
                {{ formatDateTime(row.deadline) }}
              </template>
            </el-table-column>
            <el-table-column prop="days_until_deadline" label="剩余" width="80">
              <template #default="{ row }">
                <el-tag :type="row.days_until_deadline <= 2 ? 'danger' : 'warning'" size="small">
                  {{ row.days_until_deadline }}天
                </el-tag>
              </template>
            </el-table-column>
          </el-table>
        </el-card>
      </el-col>
    </el-row>

    <el-row :gutter="20" class="mt-20">
      <el-col :span="24">
        <el-card>
          <template #header>
            <span>最近活动</span>
          </template>
          <el-timeline>
            <el-timeline-item
              v-for="activity in recentActivities"
              :key="activity.id"
              :timestamp="formatDateTime(activity.created_at)"
              :type="getActivityType(activity.action)"
            >
              <strong>{{ activity.user_name }}</strong>
              {{ getActionLabel(activity.action) }}
              <el-tag size="small">{{ activity.object_repr }}</el-tag>
              <div v-if="activity.description" class="activity-desc">
                {{ activity.description }}
              </div>
            </el-timeline-item>
          </el-timeline>
        </el-card>
      </el-col>
    </el-row>
  </div>
</template>

<script setup lang="ts">
import { ref, computed, onMounted } from 'vue'
import { use } from 'echarts/core'
import { CanvasRenderer } from 'echarts/renderers'
import { PieChart, BarChart, LineChart } from 'echarts/charts'
import {
  TitleComponent, TooltipComponent, LegendComponent,
  GridComponent, DatasetComponent
} from 'echarts/components'
import VChart from 'vue-echarts'
import dayjs from 'dayjs'
import { dashboardApi } from '@/api'
import type { DashboardStats, ProjectStatusStat, MonthlyTrend, ActivityLog } from '@/types'
import { ACTION_OPTIONS } from '@/utils/constants'

use([
  CanvasRenderer, PieChart, BarChart, LineChart,
  TitleComponent, TooltipComponent, LegendComponent,
  GridComponent, DatasetComponent
])

const stats = ref<DashboardStats>({
  total_projects: 0,
  active_projects: 0,
  won_projects: 0,
  lost_projects: 0,
  total_customers: 0,
  pending_requirements: 0,
  active_biddings: 0,
  upcoming_deadlines: 0,
  total_pipeline_amount: 0,
  won_amount: 0,
})

const statusStats = ref<ProjectStatusStat[]>([])
const monthlyTrend = ref<MonthlyTrend[]>([])
const recentActivities = ref<ActivityLog[]>([])
const upcomingTasks = ref<{ deadlines: any[]; biddings: any[] }>({ deadlines: [], biddings: [] })

const topStats = computed(() => [
  { title: '总项目数', value: stats.value.total_projects, icon: 'Folder', color: '#409EFF' },
  { title: '活跃项目', value: stats.value.active_projects, icon: 'TrendCharts', color: '#67C23A' },
  { title: '客户总数', value: stats.value.total_customers, icon: 'User', color: '#E6A23C' },
  { title: '待处理需求', value: stats.value.pending_requirements, icon: 'DocumentChecked', color: '#F56C6C' },
])

const statusChartOption = computed(() => ({
  tooltip: { trigger: 'item' },
  legend: { bottom: '5%', left: 'center' },
  series: [{
    type: 'pie',
    radius: ['40%', '70%'],
    avoidLabelOverlap: false,
    itemStyle: { borderRadius: 10, borderColor: '#fff', borderWidth: 2 },
    label: { show: false, position: 'center' },
    emphasis: { label: { show: true, fontSize: 20, fontWeight: 'bold' } },
    data: statusStats.value.map(s => ({ name: s.status_display, value: s.count }))
  }]
}))

const trendChartOption = computed(() => ({
  tooltip: { trigger: 'axis' },
  legend: { data: ['新建项目', '赢单项目'] },
  grid: { left: '3%', right: '4%', bottom: '3%', containLabel: true },
  xAxis: { type: 'category', data: monthlyTrend.value.map(m => m.month) },
  yAxis: { type: 'value' },
  series: [
    { name: '新建项目', type: 'bar', data: monthlyTrend.value.map(m => m.new_projects) },
    { name: '赢单项目', type: 'line', data: monthlyTrend.value.map(m => m.won_projects) }
  ]
}))

const formatDateTime = (datetime: string) => {
  return dayjs(datetime).format('MM-DD HH:mm')
}

const getActionLabel = (action: string) => {
  return ACTION_OPTIONS.find(o => o.value === action)?.label || action
}

const getActivityType = (action: string) => {
  const typeMap: Record<string, any> = {
    create: 'primary',
    update: 'success',
    delete: 'danger',
    status_change: 'warning',
  }
  return typeMap[action] || 'info'
}

const loadData = async () => {
  try {
    const [statsRes, statusRes, trendRes, activitiesRes, tasksRes] = await Promise.all([
      dashboardApi.getStats(),
      dashboardApi.getProjectStatusStats(),
      dashboardApi.getMonthlyTrend(),
      dashboardApi.getRecentActivities(),
      dashboardApi.getUpcomingTasks(),
    ])
    stats.value = statsRes as DashboardStats
    statusStats.value = statusRes as ProjectStatusStat[]
    monthlyTrend.value = trendRes as MonthlyTrend[]
    recentActivities.value = activitiesRes as ActivityLog[]
    upcomingTasks.value = tasksRes as { deadlines: any[]; biddings: any[] }
  } catch (error) {
    console.error(error)
  }
}

onMounted(() => {
  loadData()
})
</script>

<style scoped>
.dashboard {
  padding-bottom: 20px;
}

.mt-20 {
  margin-top: 20px;
}

.stat-card {
  transition: transform 0.3s;
}

.stat-card:hover {
  transform: translateY(-5px);
}

.stat-content {
  display: flex;
  align-items: center;
}

.stat-icon {
  width: 50px;
  height: 50px;
  border-radius: 8px;
  display: flex;
  align-items: center;
  justify-content: center;
  margin-right: 15px;
}

.stat-title {
  font-size: 14px;
  color: #909399;
}

.stat-value {
  font-size: 24px;
  font-weight: bold;
  color: #303133;
  margin-top: 5px;
}

.chart {
  height: 300px;
}

.activity-desc {
  margin-top: 5px;
  color: #909399;
  font-size: 12px;
}
</style>
