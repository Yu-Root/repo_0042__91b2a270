<template>
  <div class="project-detail">
    <el-page-header @back="goBack" :title="project?.name" />

    <el-row :gutter="20" class="mt-20">
      <el-col :span="16">
        <el-card>
          <template #header>
            <div class="card-header">
              <span>项目信息</span>
              <el-tag :type="getOptionType(PROJECT_STATUS_OPTIONS, project?.status || '')">
                {{ getOptionLabel(PROJECT_STATUS_OPTIONS, project?.status || '') }}
              </el-tag>
            </div>
          </template>
          <el-descriptions :column="2" border>
            <el-descriptions-item label="客户">{{ project?.customer_name }}</el-descriptions-item>
            <el-descriptions-item label="优先级">
              <el-tag :type="getOptionType(PRIORITY_OPTIONS, project?.priority || '')">
                {{ getOptionLabel(PRIORITY_OPTIONS, project?.priority || '') }}
              </el-tag>
            </el-descriptions-item>
            <el-descriptions-item label="预计金额">{{ formatAmount(project?.expected_amount || 0) }}</el-descriptions-item>
            <el-descriptions-item label="预计成交">{{ project?.expected_close_date || '-' }}</el-descriptions-item>
            <el-descriptions-item label="销售负责人">{{ project?.sales_manager_name }}</el-descriptions-item>
            <el-descriptions-item label="售前工程师">{{ project?.presales_engineer_name || '-' }}</el-descriptions-item>
            <el-descriptions-item label="创建时间">{{ formatDate(project?.created_at || '') }}</el-descriptions-item>
            <el-descriptions-item label="更新时间">{{ formatDate(project?.updated_at || '') }}</el-descriptions-item>
            <el-descriptions-item label="项目描述" :span="2">{{ project?.description || '-' }}</el-descriptions-item>
          </el-descriptions>
        </el-card>

        <el-card class="mt-20">
          <template #header>
            <div class="card-header">
              <span>关联数据概览</span>
            </div>
          </template>
          <el-row :gutter="20">
            <el-col :span="6">
              <div class="stat-item">
                <div class="stat-value">{{ project?.requirement_count || 0 }}</div>
                <div class="stat-label">需求</div>
              </div>
            </el-col>
            <el-col :span="6">
              <div class="stat-item">
                <div class="stat-value">{{ project?.document_count || 0 }}</div>
                <div class="stat-label">方案文档</div>
              </div>
            </el-col>
            <el-col :span="6">
              <div class="stat-item">
                <div class="stat-value">{{ project?.quote_count || 0 }}</div>
                <div class="stat-label">报价版本</div>
              </div>
            </el-col>
            <el-col :span="6">
              <div class="stat-item">
                <div class="stat-value">{{ project?.bidding_count || 0 }}</div>
                <div class="stat-label">投标任务</div>
              </div>
            </el-col>
          </el-row>
        </el-card>
      </el-col>

      <el-col :span="8">
        <el-card>
          <template #header>
            <span>快捷操作</span>
          </template>
          <div class="quick-actions">
            <el-button @click="goToRequirements">查看需求</el-button>
            <el-button @click="goToDocuments">查看方案文档</el-button>
            <el-button @click="goToQuotes">查看报价</el-button>
            <el-button @click="goToBiddings">查看投标</el-button>
          </div>
        </el-card>
      </el-col>
    </el-row>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { ElMessage } from 'element-plus'
import { projectApi } from '@/api'
import type { Project } from '@/types'
import { PROJECT_STATUS_OPTIONS, PRIORITY_OPTIONS, getOptionLabel, getOptionType } from '@/utils/constants'
import dayjs from 'dayjs'

const route = useRoute()
const router = useRouter()
const projectId = Number(route.params.id)
const project = ref<Project | null>(null)

const formatAmount = (amount: number) => {
  return new Intl.NumberFormat('zh-CN', { style: 'currency', currency: 'CNY' }).format(amount)
}

const formatDate = (date: string) => {
  return dayjs(date).format('YYYY-MM-DD HH:mm')
}

const loadProject = async () => {
  try {
    const res: any = await projectApi.getDetail(projectId)
    project.value = res
  } catch (error) {
    console.error(error)
    ElMessage.error('加载项目失败')
  }
}

const goBack = () => {
  router.push('/projects')
}

const goToRequirements = () => {
  router.push({ path: '/requirements', query: { project: projectId.toString() } })
}

const goToDocuments = () => {
  router.push({ path: '/documents', query: { project: projectId.toString() } })
}

const goToQuotes = () => {
  router.push({ path: '/quotes', query: { project: projectId.toString() } })
}

const goToBiddings = () => {
  router.push({ path: '/biddings', query: { project: projectId.toString() } })
}

onMounted(() => {
  loadProject()
})
</script>

<style scoped>
.project-detail {
  padding: 20px;
}

.mt-20 {
  margin-top: 20px;
}

.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.stat-item {
  text-align: center;
  padding: 20px;
  background: #f5f7fa;
  border-radius: 8px;
}

.stat-value {
  font-size: 32px;
  font-weight: bold;
  color: #409eff;
}

.stat-label {
  margin-top: 8px;
  color: #606266;
}

.quick-actions {
  display: flex;
  flex-direction: column;
  gap: 10px;
}

.quick-actions .el-button {
  width: 100%;
}
</style>
