<template>
  <div class="biddings-page">
    <el-card>
      <template #header>
        <div class="card-header">
          <span>投标管理</span>
          <el-button type="primary" @click="handleAdd">
            <el-icon><Plus /></el-icon>新增投标
          </el-button>
        </div>
      </template>

      <el-form :model="searchForm" inline class="search-form">
        <el-form-item label="任务名称">
          <el-input v-model="searchForm.search" placeholder="搜索任务名称" clearable />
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
        <el-form-item label="招标类型">
          <el-select v-model="searchForm.bidding_type" placeholder="选择类型" clearable>
            <el-option
              v-for="item in BIDDING_TYPE_OPTIONS"
              :key="item.value"
              :label="item.label"
              :value="item.value"
            />
          </el-select>
        </el-form-item>
        <el-form-item label="状态">
          <el-select v-model="searchForm.status" placeholder="选择状态" clearable>
            <el-option
              v-for="item in BIDDING_STATUS_OPTIONS"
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
        <el-table-column prop="task_name" label="任务名称" min-width="180" show-overflow-tooltip />
        <el-table-column prop="project_name" label="所属项目" min-width="120" show-overflow-tooltip />
        <el-table-column prop="bidding_type" label="招标类型" width="110">
          <template #default="{ row }">
            {{ getOptionLabel(BIDDING_TYPE_OPTIONS, row.bidding_type) }}
          </template>
        </el-table-column>
        <el-table-column prop="bidding_number" label="招标编号" width="120" show-overflow-tooltip />
        <el-table-column prop="deadline" label="投标截止" width="140">
          <template #default="{ row }">
            <div>{{ formatDateTime(row.deadline) }}</div>
            <el-tag v-if="row.days_until_deadline !== null" :type="row.days_until_deadline <= 2 ? 'danger' : 'warning'" size="small">
              剩{{ row.days_until_deadline }}天
            </el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="bond_amount" label="保证金" width="100" align="right">
          <template #default="{ row }">
            {{ formatAmount(row.bond_amount) }}
          </template>
        </el-table-column>
        <el-table-column prop="bond_paid" label="已缴纳" width="80" align="center">
          <template #default="{ row }">
            <el-tag :type="row.bond_paid ? 'success' : 'info'" size="small">
              {{ row.bond_paid ? '是' : '否' }}
            </el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="status" label="状态" width="90">
          <template #default="{ row }">
            <el-tag :type="getOptionType(BIDDING_STATUS_OPTIONS, row.status)">
              {{ getOptionLabel(BIDDING_STATUS_OPTIONS, row.status) }}
            </el-tag>
          </template>
        </el-table-column>
        <el-table-column label="操作" width="180" fixed="right">
          <template #default="{ row }">
            <el-button type="primary" link @click="handleEdit(row)">编辑</el-button>
            <el-button type="primary" link @click="handleViewDetail(row)">详情</el-button>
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
      :title="isEdit ? '编辑投标' : '新增投标'"
      width="800px"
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
            <el-form-item label="任务名称" prop="task_name">
              <el-input v-model="form.task_name" placeholder="请输入任务名称" />
            </el-form-item>
          </el-col>
        </el-row>
        <el-row :gutter="20">
          <el-col :span="12">
            <el-form-item label="招标类型" prop="bidding_type">
              <el-select v-model="form.bidding_type" placeholder="选择类型" style="width: 100%">
                <el-option
                  v-for="item in BIDDING_TYPE_OPTIONS"
                  :key="item.value"
                  :label="item.label"
                  :value="item.value"
                />
              </el-select>
            </el-form-item>
          </el-col>
          <el-col :span="12">
            <el-form-item label="招标编号" prop="bidding_number">
              <el-input v-model="form.bidding_number" placeholder="请输入招标编号" />
            </el-form-item>
          </el-col>
        </el-row>
        <el-row :gutter="20">
          <el-col :span="12">
            <el-form-item label="采购单位" prop="purchaser">
              <el-input v-model="form.purchaser" placeholder="请输入采购单位" />
            </el-form-item>
          </el-col>
          <el-col :span="12">
            <el-form-item label="代理机构" prop="agency">
              <el-input v-model="form.agency" placeholder="请输入代理机构" />
            </el-form-item>
          </el-col>
        </el-row>
        <el-row :gutter="20">
          <el-col :span="12">
            <el-form-item label="发布日期" prop="publish_date">
              <el-date-picker v-model="form.publish_date" type="date" placeholder="选择日期" style="width: 100%" value-format="YYYY-MM-DD" />
            </el-form-item>
          </el-col>
          <el-col :span="12">
            <el-form-item label="投标截止" prop="deadline">
              <el-date-picker v-model="form.deadline" type="datetime" placeholder="选择时间" style="width: 100%" value-format="YYYY-MM-DD HH:mm:ss" />
            </el-form-item>
          </el-col>
        </el-row>
        <el-row :gutter="20">
          <el-col :span="12">
            <el-form-item label="开标时间" prop="opening_date">
              <el-date-picker v-model="form.opening_date" type="datetime" placeholder="选择时间" style="width: 100%" value-format="YYYY-MM-DD HH:mm:ss" />
            </el-form-item>
          </el-col>
          <el-col :span="12">
            <el-form-item label="保证金" prop="bond_amount">
              <el-input-number v-model="form.bond_amount" :min="0" :precision="2" style="width: 100%" />
            </el-form-item>
          </el-col>
        </el-row>
        <el-row :gutter="20">
          <el-col :span="12">
            <el-form-item label="已缴纳" prop="bond_paid">
              <el-switch v-model="form.bond_paid" />
            </el-form-item>
          </el-col>
          <el-col :span="12">
            <el-form-item label="状态" prop="status">
              <el-select v-model="form.status" placeholder="选择状态" style="width: 100%">
                <el-option
                  v-for="item in BIDDING_STATUS_OPTIONS"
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
            <el-form-item label="投标金额" prop="bid_amount">
              <el-input-number v-model="form.bid_amount" :min="0" :precision="2" style="width: 100%" />
            </el-form-item>
          </el-col>
          <el-col :span="12">
            <el-form-item label="负责人" prop="responsible_person">
              <el-select v-model="form.responsible_person" placeholder="选择负责人" style="width: 100%">
                <el-option label="admin" :value="1" />
                <el-option label="sales" :value="2" />
              </el-select>
            </el-form-item>
          </el-col>
        </el-row>
        <el-form-item label="备注" prop="remark">
          <el-input v-model="form.remark" type="textarea" :rows="3" placeholder="请输入备注" />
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
import { biddingApi, projectApi } from '@/api'
import type { BiddingTask, Project } from '@/types'
import { BIDDING_TYPE_OPTIONS, BIDDING_STATUS_OPTIONS, getOptionLabel, getOptionType } from '@/utils/constants'
import dayjs from 'dayjs'

const route = useRoute()
const loading = ref(false)
const submitLoading = ref(false)
const dialogVisible = ref(false)
const isEdit = ref(false)
const formRef = ref<FormInstance>()
const tableData = ref<BiddingTask[]>([])
const projectOptions = ref<Project[]>([])

const searchForm = reactive({
  search: '',
  project: route.query.project || '',
  bidding_type: '',
  status: '',
})

const pagination = reactive({
  page: 1,
  pageSize: 20,
  total: 0,
})

const form = reactive<Partial<BiddingTask>>({
  project: undefined,
  task_name: '',
  bidding_type: 'open',
  bidding_number: '',
  purchaser: '',
  agency: '',
  publish_date: '',
  deadline: '',
  opening_date: '',
  bond_amount: 0,
  bond_paid: false,
  status: 'preparing',
  bid_amount: undefined,
  responsible_person: undefined,
  remark: '',
})

const rules: FormRules = {
  project: [{ required: true, message: '请选择所属项目', trigger: 'change' }],
  task_name: [{ required: true, message: '请输入任务名称', trigger: 'blur' }],
  bidding_type: [{ required: true, message: '请选择招标类型', trigger: 'change' }],
  deadline: [{ required: true, message: '请选择投标截止时间', trigger: 'change' }],
  status: [{ required: true, message: '请选择状态', trigger: 'change' }],
  responsible_person: [{ required: true, message: '请选择负责人', trigger: 'change' }],
}

const formatAmount = (amount: number) => {
  return new Intl.NumberFormat('zh-CN', { style: 'currency', currency: 'CNY' }).format(amount)
}

const formatDateTime = (datetime: string) => {
  return dayjs(datetime).format('MM-DD HH:mm')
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
    const res: any = await biddingApi.getList({
      page: pagination.page,
      page_size: pagination.pageSize,
      search: searchForm.search,
      project: searchForm.project,
      bidding_type: searchForm.bidding_type,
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
  searchForm.bidding_type = ''
  searchForm.status = ''
  handleSearch()
}

const handleAdd = () => {
  isEdit.value = false
  Object.assign(form, {
    project: undefined,
    task_name: '',
    bidding_type: 'open',
    bidding_number: '',
    purchaser: '',
    agency: '',
    publish_date: '',
    deadline: '',
    opening_date: '',
    bond_amount: 0,
    bond_paid: false,
    status: 'preparing',
    bid_amount: undefined,
    responsible_person: undefined,
    remark: '',
  })
  dialogVisible.value = true
}

const handleEdit = (row: BiddingTask) => {
  isEdit.value = true
  Object.assign(form, row)
  dialogVisible.value = true
}

const handleViewDetail = (row: BiddingTask) => {
  ElMessage.info(`查看投标详情: ${row.task_name}`)
}

const handleSubmit = async () => {
  if (!formRef.value) return
  
  await formRef.value.validate(async (valid) => {
    if (valid) {
      submitLoading.value = true
      try {
        if (isEdit.value && form.id) {
          await biddingApi.update(form.id, form)
          ElMessage.success('更新成功')
        } else {
          await biddingApi.create(form)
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

const handleDelete = (row: BiddingTask) => {
  ElMessageBox.confirm('确定要删除该投标任务吗？', '提示', {
    confirmButtonText: '确定',
    cancelButtonText: '取消',
    type: 'warning',
  }).then(async () => {
    try {
      await biddingApi.delete(row.id)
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
