<template>
  <div class="projects-page">
    <el-card>
      <template #header>
        <div class="card-header">
          <span>项目管理</span>
          <el-button type="primary" @click="handleAdd">
            <el-icon><Plus /></el-icon>新增项目
          </el-button>
        </div>
      </template>

      <el-form :model="searchForm" inline class="search-form">
        <el-form-item label="项目名称">
          <el-input v-model="searchForm.search" placeholder="搜索项目名称" clearable />
        </el-form-item>
        <el-form-item label="客户">
          <el-select v-model="searchForm.customer" placeholder="选择客户" clearable filterable>
            <el-option
              v-for="item in customerOptions"
              :key="item.id"
              :label="item.name"
              :value="item.id"
            />
          </el-select>
        </el-form-item>
        <el-form-item label="项目状态">
          <el-select v-model="searchForm.status" placeholder="选择状态" clearable>
            <el-option
              v-for="item in PROJECT_STATUS_OPTIONS"
              :key="item.value"
              :label="item.label"
              :value="item.value"
            />
          </el-select>
        </el-form-item>
        <el-form-item label="优先级">
          <el-select v-model="searchForm.priority" placeholder="选择优先级" clearable>
            <el-option
              v-for="item in PRIORITY_OPTIONS"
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
        <el-table-column prop="name" label="项目名称" min-width="150" show-overflow-tooltip>
          <template #default="{ row }">
            <el-link type="primary" @click="handleViewDetail(row)">{{ row.name }}</el-link>
          </template>
        </el-table-column>
        <el-table-column prop="customer_name" label="客户" min-width="120" show-overflow-tooltip />
        <el-table-column prop="status" label="状态" width="100">
          <template #default="{ row }">
            <el-tag :type="getOptionType(PROJECT_STATUS_OPTIONS, row.status)">
              {{ getOptionLabel(PROJECT_STATUS_OPTIONS, row.status) }}
            </el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="priority" label="优先级" width="80">
          <template #default="{ row }">
            <el-tag :type="getOptionType(PRIORITY_OPTIONS, row.priority)">
              {{ getOptionLabel(PRIORITY_OPTIONS, row.priority) }}
            </el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="expected_amount" label="预计金额" width="120" align="right">
          <template #default="{ row }">
            {{ formatAmount(row.expected_amount) }}
          </template>
        </el-table-column>
        <el-table-column prop="expected_close_date" label="预计成交" width="110">
          <template #default="{ row }">
            {{ row.expected_close_date || '-' }}
          </template>
        </el-table-column>
        <el-table-column label="关联数据" width="180">
          <template #default="{ row }">
            <el-space>
              <el-tag size="small" v-if="row.requirement_count">需求:{{ row.requirement_count }}</el-tag>
              <el-tag size="small" v-if="row.document_count">文档:{{ row.document_count }}</el-tag>
              <el-tag size="small" v-if="row.quote_count">报价:{{ row.quote_count }}</el-tag>
              <el-tag size="small" v-if="row.bidding_count">投标:{{ row.bidding_count }}</el-tag>
            </el-space>
          </template>
        </el-table-column>
        <el-table-column label="操作" width="200" fixed="right">
          <template #default="{ row }">
            <el-button type="primary" link @click="handleViewDetail(row)">详情</el-button>
            <el-button type="primary" link @click="handleEdit(row)">编辑</el-button>
            <el-dropdown @command="(cmd) => handleStatusChange(row, cmd)">
              <el-button type="primary" link>
                变更状态<el-icon class="el-icon--right"><ArrowDown /></el-icon>
              </el-button>
              <template #dropdown>
                <el-dropdown-menu>
                  <el-dropdown-item
                    v-for="status in PROJECT_STATUS_OPTIONS"
                    :key="status.value"
                    :command="status.value"
                    :disabled="row.status === status.value"
                  >
                    {{ status.label }}
                  </el-dropdown-item>
                </el-dropdown-menu>
              </template>
            </el-dropdown>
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
      :title="isEdit ? '编辑项目' : '新增项目'"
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
            <el-form-item label="项目名称" prop="name">
              <el-input v-model="form.name" placeholder="请输入项目名称" />
            </el-form-item>
          </el-col>
          <el-col :span="12">
            <el-form-item label="客户" prop="customer">
              <el-select v-model="form.customer" placeholder="选择客户" style="width: 100%" filterable>
                <el-option
                  v-for="item in customerOptions"
                  :key="item.id"
                  :label="item.name"
                  :value="item.id"
                />
              </el-select>
            </el-form-item>
          </el-col>
        </el-row>
        <el-row :gutter="20">
          <el-col :span="12">
            <el-form-item label="项目状态" prop="status">
              <el-select v-model="form.status" placeholder="选择状态" style="width: 100%">
                <el-option
                  v-for="item in PROJECT_STATUS_OPTIONS"
                  :key="item.value"
                  :label="item.label"
                  :value="item.value"
                />
              </el-select>
            </el-form-item>
          </el-col>
          <el-col :span="12">
            <el-form-item label="优先级" prop="priority">
              <el-select v-model="form.priority" placeholder="选择优先级" style="width: 100%">
                <el-option
                  v-for="item in PRIORITY_OPTIONS"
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
            <el-form-item label="预计金额" prop="expected_amount">
              <el-input-number v-model="form.expected_amount" :min="0" :precision="2" style="width: 100%" />
            </el-form-item>
          </el-col>
          <el-col :span="12">
            <el-form-item label="预计成交" prop="expected_close_date">
              <el-date-picker v-model="form.expected_close_date" type="date" placeholder="选择日期" style="width: 100%" value-format="YYYY-MM-DD" />
            </el-form-item>
          </el-col>
        </el-row>
        <el-row :gutter="20">
          <el-col :span="12">
            <el-form-item label="销售负责人" prop="sales_manager">
              <el-select v-model="form.sales_manager" placeholder="选择负责人" style="width: 100%">
                <el-option
                  v-for="user in userOptions"
                  :key="user.id"
                  :label="user.username"
                  :value="user.id"
                />
              </el-select>
            </el-form-item>
          </el-col>
          <el-col :span="12">
            <el-form-item label="售前工程师" prop="presales_engineer">
              <el-select v-model="form.presales_engineer" placeholder="选择工程师" style="width: 100%" clearable>
                <el-option
                  v-for="user in userOptions"
                  :key="user.id"
                  :label="user.username"
                  :value="user.id"
                />
              </el-select>
            </el-form-item>
          </el-col>
        </el-row>
        <el-form-item label="项目描述" prop="description">
          <el-input v-model="form.description" type="textarea" :rows="4" placeholder="请输入项目描述" />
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
import { useRoute, useRouter } from 'vue-router'
import { ElMessage, ElMessageBox } from 'element-plus'
import type { FormInstance, FormRules } from 'element-plus'
import { projectApi, customerApi, userApi } from '@/api'
import type { Project, Customer, User } from '@/types'
import { PROJECT_STATUS_OPTIONS, PRIORITY_OPTIONS, getOptionLabel, getOptionType } from '@/utils/constants'

const route = useRoute()
const router = useRouter()
const loading = ref(false)
const submitLoading = ref(false)
const dialogVisible = ref(false)
const isEdit = ref(false)
const formRef = ref<FormInstance>()
const tableData = ref<Project[]>([])
const customerOptions = ref<Customer[]>([])
const userOptions = ref<User[]>([])

const searchForm = reactive({
  search: '',
  customer: route.query.customer || '',
  status: '',
  priority: '',
})

const pagination = reactive({
  page: 1,
  pageSize: 20,
  total: 0,
})

const form = reactive<Partial<Project>>({
  name: '',
  customer: undefined,
  status: 'prospect',
  priority: 'medium',
  expected_amount: 0,
  expected_close_date: '',
  sales_manager: undefined,
  presales_engineer: undefined,
  description: '',
})

const rules: FormRules = {
  name: [{ required: true, message: '请输入项目名称', trigger: 'blur' }],
  customer: [{ required: true, message: '请选择客户', trigger: 'change' }],
  status: [{ required: true, message: '请选择项目状态', trigger: 'change' }],
  priority: [{ required: true, message: '请选择优先级', trigger: 'change' }],
  sales_manager: [{ required: true, message: '请选择销售负责人', trigger: 'change' }],
}

const formatAmount = (amount: number) => {
  return new Intl.NumberFormat('zh-CN', { style: 'currency', currency: 'CNY' }).format(amount)
}

const loadCustomers = async () => {
  try {
    const res: any = await customerApi.getList({ page_size: 1000 })
    customerOptions.value = res.results
  } catch (error) {
    console.error(error)
  }
}

const loadUsers = async () => {
  try {
    const res: any = await userApi.getList({ page_size: 1000 })
    userOptions.value = res.results
  } catch (error) {
    console.error(error)
  }
}

const loadData = async () => {
  loading.value = true
  try {
    const res: any = await projectApi.getList({
      page: pagination.page,
      page_size: pagination.pageSize,
      search: searchForm.search,
      customer: searchForm.customer,
      status: searchForm.status,
      priority: searchForm.priority,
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
  searchForm.customer = ''
  searchForm.status = ''
  searchForm.priority = ''
  handleSearch()
}

const handleAdd = () => {
  isEdit.value = false
  Object.assign(form, {
    name: '',
    customer: undefined,
    status: 'prospect',
    priority: 'medium',
    expected_amount: 0,
    expected_close_date: '',
    sales_manager: undefined,
    presales_engineer: undefined,
    description: '',
  })
  dialogVisible.value = true
}

const handleEdit = (row: Project) => {
  isEdit.value = true
  Object.assign(form, row)
  dialogVisible.value = true
}

const handleViewDetail = (row: Project) => {
  router.push(`/projects/${row.id}`)
}

const handleSubmit = async () => {
  if (!formRef.value) return
  
  await formRef.value.validate(async (valid) => {
    if (valid) {
      submitLoading.value = true
      try {
        if (isEdit.value && form.id) {
          await projectApi.update(form.id, form)
          ElMessage.success('更新成功')
        } else {
          await projectApi.create(form)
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

const handleStatusChange = async (row: Project, status: string) => {
  try {
    await projectApi.changeStatus(row.id, status)
    ElMessage.success('状态变更成功')
    loadData()
  } catch (error) {
    console.error(error)
  }
}

const handleDelete = (row: Project) => {
  ElMessageBox.confirm('确定要删除该项目吗？', '提示', {
    confirmButtonText: '确定',
    cancelButtonText: '取消',
    type: 'warning',
  }).then(async () => {
    try {
      await projectApi.delete(row.id)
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
  loadCustomers()
  loadUsers()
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
