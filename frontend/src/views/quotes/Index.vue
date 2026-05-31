<template>
  <div class="quotes-page">
    <el-card>
      <template #header>
        <div class="card-header">
          <span>报价管理</span>
          <el-button type="primary" @click="handleAdd">
            <el-icon><Plus /></el-icon>新增报价
          </el-button>
        </div>
      </template>

      <el-form :model="searchForm" inline class="search-form">
        <el-form-item label="版本名称">
          <el-input v-model="searchForm.search" placeholder="搜索版本名称" clearable />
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
        <el-form-item label="状态">
          <el-select v-model="searchForm.status" placeholder="选择状态" clearable>
            <el-option
              v-for="item in QUOTE_STATUS_OPTIONS"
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
        <el-table-column prop="version_name" label="版本名称" min-width="150" show-overflow-tooltip />
        <el-table-column prop="project_name" label="所属项目" min-width="120" show-overflow-tooltip />
        <el-table-column prop="version_number" label="版本号" width="80" align="center" />
        <el-table-column prop="total_amount" label="总金额" width="120" align="right">
          <template #default="{ row }">
            {{ formatAmount(row.total_amount) }}
          </template>
        </el-table-column>
        <el-table-column prop="discount_amount" label="折扣" width="100" align="right">
          <template #default="{ row }">
            {{ formatAmount(row.discount_amount) }}
          </template>
        </el-table-column>
        <el-table-column prop="final_amount" label="最终金额" width="120" align="right">
          <template #default="{ row }">
            <strong>{{ formatAmount(row.final_amount) }}</strong>
          </template>
        </el-table-column>
        <el-table-column prop="status" label="状态" width="100">
          <template #default="{ row }">
            <el-tag :type="getOptionType(QUOTE_STATUS_OPTIONS, row.status)">
              {{ getOptionLabel(QUOTE_STATUS_OPTIONS, row.status) }}
            </el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="valid_until" label="有效期至" width="110">
          <template #default="{ row }">
            {{ row.valid_until || '-' }}
          </template>
        </el-table-column>
        <el-table-column label="操作" width="200" fixed="right">
          <template #default="{ row }">
            <el-button type="primary" link @click="handleEdit(row)">编辑</el-button>
            <el-button type="primary" link @click="handleViewItems(row)">明细</el-button>
            <el-button v-if="row.status === 'pending_approval'" type="success" link @click="handleApprove(row)">审批</el-button>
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
      :title="isEdit ? '编辑报价' : '新增报价'"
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
            <el-form-item label="版本名称" prop="version_name">
              <el-input v-model="form.version_name" placeholder="如: 标准版报价" />
            </el-form-item>
          </el-col>
        </el-row>
        <el-row :gutter="20">
          <el-col :span="12">
            <el-form-item label="版本号" prop="version_number">
              <el-input-number v-model="form.version_number" :min="1" style="width: 100%" />
            </el-form-item>
          </el-col>
          <el-col :span="12">
            <el-form-item label="有效期至" prop="valid_until">
              <el-date-picker v-model="form.valid_until" type="date" placeholder="选择日期" style="width: 100%" value-format="YYYY-MM-DD" />
            </el-form-item>
          </el-col>
        </el-row>
        <el-row :gutter="20">
          <el-col :span="12">
            <el-form-item label="总金额" prop="total_amount">
              <el-input-number v-model="form.total_amount" :min="0" :precision="2" style="width: 100%" />
            </el-form-item>
          </el-col>
          <el-col :span="12">
            <el-form-item label="折扣金额" prop="discount_amount">
              <el-input-number v-model="form.discount_amount" :min="0" :precision="2" style="width: 100%" />
            </el-form-item>
          </el-col>
        </el-row>
        <el-row :gutter="20">
          <el-col :span="12">
            <el-form-item label="最终金额">
              <el-input :model-value="(form.total_amount || 0) - (form.discount_amount || 0)" disabled style="width: 100%" />
            </el-form-item>
          </el-col>
          <el-col :span="12">
            <el-form-item label="状态" prop="status">
              <el-select v-model="form.status" placeholder="选择状态" style="width: 100%">
                <el-option
                  v-for="item in QUOTE_STATUS_OPTIONS"
                  :key="item.value"
                  :label="item.label"
                  :value="item.value"
                />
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

    <el-dialog v-model="itemsDialogVisible" title="报价明细" width="800px">
      <div v-if="currentQuote">
        <el-descriptions :column="3" border class="mb-20">
          <el-descriptions-item label="版本">{{ currentQuote.version_name }}</el-descriptions-item>
          <el-descriptions-item label="总金额">{{ formatAmount(currentQuote.total_amount) }}</el-descriptions-item>
          <el-descriptions-item label="最终金额">{{ formatAmount(currentQuote.final_amount) }}</el-descriptions-item>
        </el-descriptions>
        <el-table :data="quoteItems" size="small" border>
          <el-table-column prop="item_name" label="项目名称" min-width="150" />
          <el-table-column prop="quantity" label="数量" width="80" align="center" />
          <el-table-column prop="unit" label="单位" width="60" />
          <el-table-column prop="unit_price" label="单价" width="100" align="right">
            <template #default="{ row }">
              {{ formatAmount(row.unit_price) }}
            </template>
          </el-table-column>
          <el-table-column prop="total_price" label="总价" width="100" align="right">
            <template #default="{ row }">
              {{ formatAmount(row.total_price) }}
            </template>
          </el-table-column>
        </el-table>
      </div>
    </el-dialog>
  </div>
</template>

<script setup lang="ts">
import { ref, reactive, onMounted } from 'vue'
import { useRoute } from 'vue-router'
import { ElMessage, ElMessageBox } from 'element-plus'
import type { FormInstance, FormRules } from 'element-plus'
import { quoteApi, projectApi } from '@/api'
import type { QuoteVersion, Project, QuoteItem } from '@/types'
import { QUOTE_STATUS_OPTIONS, getOptionLabel, getOptionType } from '@/utils/constants'

const route = useRoute()
const loading = ref(false)
const submitLoading = ref(false)
const dialogVisible = ref(false)
const itemsDialogVisible = ref(false)
const isEdit = ref(false)
const formRef = ref<FormInstance>()
const tableData = ref<QuoteVersion[]>([])
const projectOptions = ref<Project[]>([])
const currentQuote = ref<QuoteVersion | null>(null)
const quoteItems = ref<QuoteItem[]>([])

const searchForm = reactive({
  search: '',
  project: route.query.project || '',
  status: '',
})

const pagination = reactive({
  page: 1,
  pageSize: 20,
  total: 0,
})

const form = reactive<Partial<QuoteVersion>>({
  project: undefined,
  version_name: '',
  version_number: 1,
  total_amount: 0,
  discount_amount: 0,
  valid_until: '',
  status: 'draft',
  remark: '',
})

const rules: FormRules = {
  project: [{ required: true, message: '请选择所属项目', trigger: 'change' }],
  version_name: [{ required: true, message: '请输入版本名称', trigger: 'blur' }],
  version_number: [{ required: true, message: '请输入版本号', trigger: 'blur' }],
  total_amount: [{ required: true, message: '请输入总金额', trigger: 'blur' }],
  status: [{ required: true, message: '请选择状态', trigger: 'change' }],
}

const formatAmount = (amount: number) => {
  return new Intl.NumberFormat('zh-CN', { style: 'currency', currency: 'CNY' }).format(amount)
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
    const res: any = await quoteApi.getList({
      page: pagination.page,
      page_size: pagination.pageSize,
      search: searchForm.search,
      project: searchForm.project,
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
  searchForm.status = ''
  handleSearch()
}

const handleAdd = () => {
  isEdit.value = false
  Object.assign(form, {
    project: undefined,
    version_name: '',
    version_number: 1,
    total_amount: 0,
    discount_amount: 0,
    valid_until: '',
    status: 'draft',
    remark: '',
  })
  dialogVisible.value = true
}

const handleEdit = (row: QuoteVersion) => {
  isEdit.value = true
  Object.assign(form, row)
  dialogVisible.value = true
}

const handleViewItems = async (row: QuoteVersion) => {
  currentQuote.value = row
  try {
    const res: any = await quoteApi.getDetail(row.id)
    quoteItems.value = res.items || []
    itemsDialogVisible.value = true
  } catch (error) {
    console.error(error)
  }
}

const handleApprove = async (row: QuoteVersion) => {
  try {
    await quoteApi.approve(row.id)
    ElMessage.success('审批成功')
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
          await quoteApi.update(form.id, form)
          ElMessage.success('更新成功')
        } else {
          await quoteApi.create(form)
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

const handleDelete = (row: QuoteVersion) => {
  ElMessageBox.confirm('确定要删除该报价吗？', '提示', {
    confirmButtonText: '确定',
    cancelButtonText: '取消',
    type: 'warning',
  }).then(async () => {
    try {
      await quoteApi.delete(row.id)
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

.mb-20 {
  margin-bottom: 20px;
}
</style>
