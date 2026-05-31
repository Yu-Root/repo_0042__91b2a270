<template>
  <div class="winloss-page">
    <el-card>
      <template #header>
        <div class="card-header">
          <span>赢输单统计</span>
          <el-button type="primary" @click="handleAdd">
            <el-icon><Plus /></el-icon>记录赢输单
          </el-button>
        </div>
      </template>

      <el-row :gutter="20" class="mb-20">
        <el-col :span="6">
          <el-statistic title="赢单数" :value="stats.wonCount">
            <template #suffix>个</template>
          </el-statistic>
        </el-col>
        <el-col :span="6">
          <el-statistic title="赢单金额" :value="stats.wonAmount" :precision="2" prefix="¥" />
        </el-col>
        <el-col :span="6">
          <el-statistic title="输单数" :value="stats.lostCount">
            <template #suffix>个</template>
          </el-statistic>
        </el-col>
        <el-col :span="6">
          <el-statistic title="输单金额" :value="stats.lostAmount" :precision="2" prefix="¥" />
        </el-col>
      </el-row>

      <el-form :model="searchForm" inline class="search-form">
        <el-form-item label="项目">
          <el-input v-model="searchForm.search" placeholder="搜索项目名称" clearable />
        </el-form-item>
        <el-form-item label="结果">
          <el-select v-model="searchForm.result" placeholder="选择结果" clearable>
            <el-option
              v-for="item in WIN_LOSS_RESULT_OPTIONS"
              :key="item.value"
              :label="item.label"
              :value="item.value"
            />
          </el-select>
        </el-form-item>
        <el-form-item label="输单原因">
          <el-select v-model="searchForm.lost_reason" placeholder="选择原因" clearable>
            <el-option
              v-for="item in LOST_REASON_OPTIONS"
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
        <el-table-column prop="project_name" label="项目名称" min-width="180" show-overflow-tooltip />
        <el-table-column prop="customer_name" label="客户" min-width="120" show-overflow-tooltip />
        <el-table-column prop="result" label="结果" width="90">
          <template #default="{ row }">
            <el-tag :type="getOptionType(WIN_LOSS_RESULT_OPTIONS, row.result)">
              {{ getOptionLabel(WIN_LOSS_RESULT_OPTIONS, row.result) }}
            </el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="final_amount" label="最终金额" width="120" align="right">
          <template #default="{ row }">
            {{ row.final_amount ? formatAmount(row.final_amount) : '-' }}
          </template>
        </el-table-column>
        <el-table-column prop="competitor" label="竞争对手" width="120" show-overflow-tooltip>
          <template #default="{ row }">
            {{ row.competitor || '-' }}
          </template>
        </el-table-column>
        <el-table-column prop="competitor_price" label="对手报价" width="120" align="right">
          <template #default="{ row }">
            {{ row.competitor_price ? formatAmount(row.competitor_price) : '-' }}
          </template>
        </el-table-column>
        <el-table-column prop="lost_reason" label="输单原因" width="100">
          <template #default="{ row }">
            {{ row.lost_reason ? getOptionLabel(LOST_REASON_OPTIONS, row.lost_reason) : '-' }}
          </template>
        </el-table-column>
        <el-table-column prop="recorded_by_name" label="记录人" width="100" />
        <el-table-column prop="recorded_at" label="记录时间" width="160">
          <template #default="{ row }">
            {{ formatDate(row.recorded_at) }}
          </template>
        </el-table-column>
        <el-table-column label="操作" width="120" fixed="right">
          <template #default="{ row }">
            <el-button type="primary" link @click="handleEdit(row)">编辑</el-button>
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
      :title="isEdit ? '编辑赢输单记录' : '新增赢输单记录'"
      width="700px"
    >
      <el-form
        ref="formRef"
        :model="form"
        :rules="rules"
        label-width="100px"
      >
        <el-form-item label="项目" prop="project">
          <el-select v-model="form.project" placeholder="选择项目" style="width: 100%" filterable>
            <el-option
              v-for="item in projectOptions"
              :key="item.id"
              :label="item.name"
              :value="item.id"
            />
          </el-select>
        </el-form-item>
        <el-form-item label="结果" prop="result">
          <el-radio-group v-model="form.result">
            <el-radio-button v-for="item in WIN_LOSS_RESULT_OPTIONS" :key="item.value" :label="item.value">
              {{ item.label }}
            </el-radio-button>
          </el-radio-group>
        </el-form-item>
        <el-form-item label="最终金额" prop="final_amount">
          <el-input-number v-model="form.final_amount" :min="0" :precision="2" style="width: 100%" />
        </el-form-item>
        <el-row :gutter="20">
          <el-col :span="12">
            <el-form-item label="竞争对手" prop="competitor">
              <el-input v-model="form.competitor" placeholder="请输入竞争对手" />
            </el-form-item>
          </el-col>
          <el-col :span="12">
            <el-form-item label="对手报价" prop="competitor_price">
              <el-input-number v-model="form.competitor_price" :min="0" :precision="2" style="width: 100%" />
            </el-form-item>
          </el-col>
        </el-row>
        <el-form-item v-if="form.result === 'lost'" label="输单原因" prop="lost_reason">
          <el-select v-model="form.lost_reason" placeholder="选择输单原因" style="width: 100%" clearable>
            <el-option
              v-for="item in LOST_REASON_OPTIONS"
              :key="item.value"
              :label="item.label"
              :value="item.value"
            />
          </el-select>
        </el-form-item>
        <el-form-item v-if="form.result === 'lost'" label="详细原因" prop="lost_reason_detail">
          <el-input v-model="form.lost_reason_detail" type="textarea" :rows="3" placeholder="请输入输单详细原因" />
        </el-form-item>
        <el-form-item label="经验教训" prop="lessons_learned">
          <el-input v-model="form.lessons_learned" type="textarea" :rows="4" placeholder="请输入经验教训" />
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
import { ref, reactive, onMounted, computed } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'
import type { FormInstance, FormRules } from 'element-plus'
import { winLossApi, projectApi } from '@/api'
import type { WinLossRecord, Project } from '@/types'
import { WIN_LOSS_RESULT_OPTIONS, LOST_REASON_OPTIONS, getOptionLabel, getOptionType } from '@/utils/constants'
import dayjs from 'dayjs'

const loading = ref(false)
const submitLoading = ref(false)
const dialogVisible = ref(false)
const isEdit = ref(false)
const formRef = ref<FormInstance>()
const tableData = ref<WinLossRecord[]>([])
const projectOptions = ref<Project[]>([])

const searchForm = reactive({
  search: '',
  result: '',
  lost_reason: '',
})

const pagination = reactive({
  page: 1,
  pageSize: 20,
  total: 0,
})

const form = reactive<Partial<WinLossRecord>>({
  project: undefined,
  result: 'won',
  final_amount: undefined,
  competitor: '',
  competitor_price: undefined,
  lost_reason: '',
  lost_reason_detail: '',
  lessons_learned: '',
})

const rules: FormRules = {
  project: [{ required: true, message: '请选择项目', trigger: 'change' }],
  result: [{ required: true, message: '请选择结果', trigger: 'change' }],
}

const stats = computed(() => {
  const won = tableData.value.filter(r => r.result === 'won')
  const lost = tableData.value.filter(r => r.result === 'lost')
  return {
    wonCount: won.length,
    wonAmount: won.reduce((sum, r) => sum + (r.final_amount || 0), 0),
    lostCount: lost.length,
    lostAmount: lost.reduce((sum, r) => sum + (r.final_amount || 0), 0),
  }
})

const formatAmount = (amount: number) => {
  return new Intl.NumberFormat('zh-CN', { style: 'currency', currency: 'CNY' }).format(amount)
}

const formatDate = (date: string) => {
  return dayjs(date).format('YYYY-MM-DD HH:mm')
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
    const res: any = await winLossApi.getList({
      page: pagination.page,
      page_size: pagination.pageSize,
      search: searchForm.search,
      result: searchForm.result,
      lost_reason: searchForm.lost_reason,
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
  searchForm.result = ''
  searchForm.lost_reason = ''
  handleSearch()
}

const handleAdd = () => {
  isEdit.value = false
  Object.assign(form, {
    project: undefined,
    result: 'won',
    final_amount: undefined,
    competitor: '',
    competitor_price: undefined,
    lost_reason: '',
    lost_reason_detail: '',
    lessons_learned: '',
  })
  dialogVisible.value = true
}

const handleEdit = (row: WinLossRecord) => {
  isEdit.value = true
  Object.assign(form, row)
  dialogVisible.value = true
}

const handleSubmit = async () => {
  if (!formRef.value) return
  
  await formRef.value.validate(async (valid) => {
    if (valid) {
      submitLoading.value = true
      try {
        if (isEdit.value && form.id) {
          await winLossApi.update(form.id, form)
          ElMessage.success('更新成功')
        } else {
          await winLossApi.create(form)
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

const handleDelete = (row: WinLossRecord) => {
  ElMessageBox.confirm('确定要删除该记录吗？', '提示', {
    confirmButtonText: '确定',
    cancelButtonText: '取消',
    type: 'warning',
  }).then(async () => {
    try {
      await winLossApi.delete(row.id)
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
