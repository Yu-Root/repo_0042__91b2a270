<template>
  <div class="deadlines-page">
    <el-card>
      <template #header>
        <div class="card-header">
          <span>交付管理</span>
          <el-button type="primary" @click="handleAdd">
            <el-icon><Plus /></el-icon>新增交付节点
          </el-button>
        </div>
      </template>

      <el-form :model="searchForm" inline class="search-form">
        <el-form-item label="任务标题">
          <el-input v-model="searchForm.search" placeholder="搜索任务标题" clearable />
        </el-form-item>
        <el-form-item label="所属项目">
          <el-select v-model="searchForm.project" placeholder="选择项目" clearable filterable>
            <el-option
              v-for="item in projectOptions"
              :key="item.id"
              :label="item.name"
              :value="item.id"
            />
          </el-select>
        </el-form-item>
        <el-form-item label="里程碑类型">
          <el-select v-model="searchForm.milestone_type" placeholder="选择类型" clearable>
            <el-option
              v-for="item in MILESTONE_TYPE_OPTIONS"
              :key="item.value"
              :label="item.label"
              :value="item.value"
            />
          </el-select>
        </el-form-item>
        <el-form-item label="状态">
          <el-select v-model="searchForm.status" placeholder="选择状态" clearable>
            <el-option
              v-for="item in DEADLINE_STATUS_OPTIONS"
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

      <el-table :data="tableData" v-loading="loading" stripe>
        <el-table-column prop="title" label="任务标题" min-width="180" show-overflow-tooltip />
        <el-table-column prop="project_name" label="所属项目" min-width="120" show-overflow-tooltip />
        <el-table-column prop="milestone_type" label="类型" width="100">
          <template #default="{ row }">
            {{ getOptionLabel(MILESTONE_TYPE_OPTIONS, row.milestone_type) }}
          </template>
        </el-table-column>
        <el-table-column prop="planned_date" label="计划日期" width="110" />
        <el-table-column prop="actual_date" label="实际日期" width="110">
          <template #default="{ row }">
            {{ row.actual_date || '-' }}
          </template>
        </el-table-column>
        <el-table-column prop="days_remaining" label="剩余天数" width="90" align="center">
          <template #default="{ row }">
            <el-tag v-if="row.days_remaining !== null" :type="row.days_remaining <= 3 ? 'danger' : row.days_remaining <= 7 ? 'warning' : 'success'" size="small">
              {{ row.days_remaining }}天
            </el-tag>
            <span v-else>-</span>
          </template>
        </el-table-column>
        <el-table-column prop="status" label="状态" width="90">
          <template #default="{ row }">
            <el-tag :type="getOptionType(DEADLINE_STATUS_OPTIONS, row.status)">
              {{ getOptionLabel(DEADLINE_STATUS_OPTIONS, row.status) }}
            </el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="responsible_person_name" label="负责人" width="100">
          <template #default="{ row }">
            {{ row.responsible_person_name || '-' }}
          </template>
        </el-table-column>
        <el-table-column label="操作" width="180" fixed="right">
          <template #default="{ row }">
            <el-button type="primary" link @click="handleEdit(row)">编辑</el-button>
            <el-button v-if="row.status !== 'completed'" type="success" link @click="handleComplete(row)">完成</el-button>
            <el-button type="danger" link @click="handleDelete(row)">删除</el-button>
          </template>
        </el-table-column>
      </el-table>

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

    <el-dialog
      v-model="dialogVisible"
      :title="isEdit ? '编辑交付节点' : '新增交付节点'"
      width="700px"
    >
      <el-form
        ref="formRef"
        :model="form"
        :rules="rules"
        label-width="100px"
      >
        <el-row :gutter="20">
          <el-col :span="12">
            <el-form-item label="所属项目" prop="project">
              <el-select v-model="form.project" placeholder="选择项目" style="width: 100%" filterable>
                <el-option
                  v-for="item in projectOptions"
                  :key="item.id"
                  :label="item.name"
                  :value="item.id"
                />
              </el-select>
            </el-form-item>
          </el-col>
          <el-col :span="12">
            <el-form-item label="里程碑类型" prop="milestone_type">
              <el-select v-model="form.milestone_type" placeholder="选择类型" style="width: 100%">
                <el-option
                  v-for="item in MILESTONE_TYPE_OPTIONS"
                  :key="item.value"
                  :label="item.label"
                  :value="item.value"
                />
              </el-select>
            </el-form-item>
          </el-col>
        </el-row>
        <el-row :gutter="20">
          <el-col :span="12">
            <el-form-item label="任务标题" prop="title">
              <el-input v-model="form.title" placeholder="请输入任务标题" />
            </el-form-item>
          </el-col>
          <el-col :span="12">
            <el-form-item label="计划日期" prop="planned_date">
              <el-date-picker v-model="form.planned_date" type="date" placeholder="选择日期" style="width: 100%" value-format="YYYY-MM-DD" />
            </el-form-item>
          </el-col>
        </el-row>
        <el-row :gutter="20">
          <el-col :span="12">
            <el-form-item label="实际日期" prop="actual_date">
              <el-date-picker v-model="form.actual_date" type="date" placeholder="选择日期" style="width: 100%" value-format="YYYY-MM-DD" clearable />
            </el-form-item>
          </el-col>
          <el-col :span="12">
            <el-form-item label="提前提醒" prop="reminder_days">
              <el-input-number v-model="form.reminder_days" :min="0" :max="30" style="width: 100%" />
            </el-form-item>
          </el-col>
        </el-row>
        <el-row :gutter="20">
          <el-col :span="12">
            <el-form-item label="状态" prop="status">
              <el-select v-model="form.status" placeholder="选择状态" style="width: 100%">
                <el-option
                  v-for="item in DEADLINE_STATUS_OPTIONS"
                  :key="item.value"
                  :label="item.label"
                  :value="item.value"
                />
              </el-select>
            </el-form-item>
          </el-col>
          <el-col :span="12">
            <el-form-item label="负责人" prop="responsible_person">
              <el-select v-model="form.responsible_person" placeholder="选择负责人" style="width: 100%" clearable>
                <el-option label="admin" :value="1" />
                <el-option label="sales" :value="2" />
              </el-select>
            </el-form-item>
          </el-col>
        </el-row>
        <el-form-item label="任务描述" prop="description">
          <el-input v-model="form.description" type="textarea" :rows="4" placeholder="请输入任务描述" />
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="dialogVisible = false">取消</el-button>
        <el-button type="primary" @click="handleSubmit" :loading="submitLoading">确定</el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script setup lang="ts">
import { ref, reactive, onMounted } from 'vue'
import { useRoute } from 'vue-router'
import { ElMessage, ElMessageBox } from 'element-plus'
import type { FormInstance, FormRules } from 'element-plus'
import { deadlineApi, projectApi } from '@/api'
import type { DeliveryDeadline, Project } from '@/types'
import { MILESTONE_TYPE_OPTIONS, DEADLINE_STATUS_OPTIONS, getOptionLabel, getOptionType } from '@/utils/constants'
import dayjs from 'dayjs'

const route = useRoute()
const loading = ref(false)
const submitLoading = ref(false)
const dialogVisible = ref(false)
const isEdit = ref(false)
const formRef = ref<FormInstance>()
const tableData = ref<DeliveryDeadline[]>([])
const projectOptions = ref<Project[]>([])

const searchForm = reactive({
  search: '',
  project: route.query.project || '',
  milestone_type: '',
  status: '',
})

const pagination = reactive({
  page: 1,
  pageSize: 20,
  total: 0,
})

const form = reactive<Partial<DeliveryDeadline>>({
  project: undefined,
  milestone_type: 'requirement',
  title: '',
  description: '',
  planned_date: '',
  actual_date: '',
  reminder_days: 3,
  status: 'pending',
  responsible_person: undefined,
})

const rules: FormRules = {
  project: [{ required: true, message: '请选择所属项目', trigger: 'change' }],
  milestone_type: [{ required: true, message: '请选择里程碑类型', trigger: 'change' }],
  title: [{ required: true, message: '请输入任务标题', trigger: 'blur' }],
  planned_date: [{ required: true, message: '请选择计划日期', trigger: 'change' }],
  status: [{ required: true, message: '请选择状态', trigger: 'change' }],
}

const loadProjects = async () => {
  try {
    const res: any = await projectApi.getList({ page_size: 1000 })
    projectOptions.value = res.results
  } catch (error) {
    console.error(error)
  }
}

const loadData = async () => {
  loading.value = true
  try {
    const res: any = await deadlineApi.getList({
      page: pagination.page,
      page_size: pagination.pageSize,
      search: searchForm.search,
      project: searchForm.project,
      milestone_type: searchForm.milestone_type,
      status: searchForm.status,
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
  searchForm.search = ''
  searchForm.project = ''
  searchForm.milestone_type = ''
  searchForm.status = ''
  handleSearch()
}

const handleAdd = () => {
  isEdit.value = false
  Object.assign(form, {
    project: undefined,
    milestone_type: 'requirement',
    title: '',
    description: '',
    planned_date: '',
    actual_date: '',
    reminder_days: 3,
    status: 'pending',
    responsible_person: undefined,
  })
  dialogVisible.value = true
}

const handleEdit = (row: DeliveryDeadline) => {
  isEdit.value = true
  Object.assign(form, row)
  dialogVisible.value = true
}

const handleComplete = async (row: DeliveryDeadline) => {
  try {
    await deadlineApi.update(row.id, {
      ...row,
      status: 'completed',
      actual_date: dayjs().format('YYYY-MM-DD'),
    })
    ElMessage.success('标记完成成功')
    loadData()
  } catch (error) {
    console.error(error)
  }
}

const handleSubmit = async () => {
  if (!formRef.value) return
  
  await formRef.value.validate(async (valid) => {
    if (valid) {
      submitLoading.value = true
      try {
        if (isEdit.value && form.id) {
          await deadlineApi.update(form.id, form)
          ElMessage.success('更新成功')
        } else {
          await deadlineApi.create(form)
          ElMessage.success('创建成功')
        }
        dialogVisible.value = false
        loadData()
      } catch (error) {
        console.error(error)
      } finally {
        submitLoading.value = false
      }
    }
  })
}

const handleDelete = (row: DeliveryDeadline) => {
  ElMessageBox.confirm('确定要删除该交付节点吗？', '提示', {
    confirmButtonText: '确定',
    cancelButtonText: '取消',
    type: 'warning',
  }).then(async () => {
    try {
      await deadlineApi.delete(row.id)
      ElMessage.success('删除成功')
      loadData()
    } catch (error) {
      console.error(error)
    }
  })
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
  loadProjects()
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
</style>
