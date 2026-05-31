<template>
  <div class="activities-page">
    <el-card>
      <template #header>
        <div class="card-header">
          <span>活动日志</span>
        </div>
      </template>

      <el-form :model="searchForm" inline class="search-form">
        <el-form-item label="操作类型">
          <el-select v-model="searchForm.action" placeholder="选择类型" clearable>
            <el-option
              v-for="item in ACTION_OPTIONS"
              :key="item.value"
              :label="item.label"
              :value="item.value"
            />
          </el-select>
        </el-form-item>
        <el-form-item>
          <el-button type="primary" @click="handleSearch">搜索</el-button>
          <el-button @click="handleReset">重置</el-button>
        </el-form-item>
      </el-form>

      <el-timeline>
        <el-timeline-item
          v-for="activity in tableData"
          :key="activity.id"
          :timestamp="formatDateTime(activity.created_at)"
          :type="getActivityType(activity.action)"
        >
          <el-card>
            <div class="activity-header">
              <strong>{{ activity.user_name }}</strong>
              <el-tag size="small" class="ml-10">{{ getActionLabel(activity.action) }}</el-tag>
              <el-tag type="info" size="small" class="ml-10">{{ activity.object_repr }}</el-tag>
            </div>
            <div v-if="activity.description" class="activity-desc">
              {{ activity.description }}
            </div>
          </el-card>
        </el-timeline-item>
      </el-timeline>

      <div class="pagination-wrapper">
        <el-pagination
          v-model:current-page="pagination.page"
          v-model:page-size="pagination.pageSize"
          :total="pagination.total"
          :page-sizes="[10, 20, 50, 100]"
          layout="total, sizes, prev, pager, next"
          @size-change="handleSizeChange"
          @current-change="handlePageChange"
        />
      </div>
    </el-card>
  </div>
</template>

<script setup lang="ts">
import { ref, reactive, onMounted } from 'vue'
import { activityApi } from '@/api'
import type { ActivityLog } from '@/types'
import { ACTION_OPTIONS, getOptionLabel } from '@/utils/constants'
import dayjs from 'dayjs'

const loading = ref(false)
const tableData = ref<ActivityLog[]>([])

const searchForm = reactive({
  action: '',
})

const pagination = reactive({
  page: 1,
  pageSize: 20,
  total: 0,
})

const formatDateTime = (datetime: string) => {
  return dayjs(datetime).format('YYYY-MM-DD HH:mm:ss')
}

const getActionLabel = (action: string) => {
  return getOptionLabel(ACTION_OPTIONS, action)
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
  loading.value = true
  try {
    const res: any = await activityApi.getList({
      page: pagination.page,
      page_size: pagination.pageSize,
      action: searchForm.action,
    })
    tableData.value = res.results
    pagination.total = res.count
  } catch (error) {
    console.error(error)
  } finally {
    loading.value = false
  }
}

const handleSearch = () => {
  pagination.page = 1
  loadData()
}

const handleReset = () => {
  searchForm.action = ''
  handleSearch()
}

const handleSizeChange = (val: number) => {
  pagination.pageSize = val
  loadData()
}

const handlePageChange = (val: number) => {
  pagination.page = val
  loadData()
}

onMounted(() => {
  loadData()
})
</script>

<style scoped>
.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.search-form {
  margin-bottom: 20px;
}

.pagination-wrapper {
  margin-top: 20px;
  display: flex;
  justify-content: flex-end;
}

.ml-10 {
  margin-left: 10px;
}

.activity-header {
  margin-bottom: 8px;
}

.activity-desc {
  color: #606266;
  font-size: 14px;
  line-height: 1.6;
}
</style>
