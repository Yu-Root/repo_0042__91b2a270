export const INDUSTRY_OPTIONS = [
  { label: '金融', value: 'finance' },
  { label: '制造业', value: 'manufacturing' },
  { label: '零售', value: 'retail' },
  { label: '医疗健康', value: 'healthcare' },
  { label: '教育', value: 'education' },
  { label: '政府', value: 'government' },
  { label: '科技', value: 'technology' },
  { label: '其他', value: 'other' },
]

export const SCALE_OPTIONS = [
  { label: '小型', value: 'small' },
  { label: '中型', value: 'medium' },
  { label: '大型', value: 'large' },
  { label: '企业级', value: 'enterprise' },
]

export const PROJECT_STATUS_OPTIONS = [
  { label: '潜在', value: 'prospect', type: 'info' },
  { label: '资格确认', value: 'qualifying', type: 'info' },
  { label: '方案阶段', value: 'proposing', type: 'primary' },
  { label: '报价阶段', value: 'quoting', type: 'primary' },
  { label: '投标阶段', value: 'bidding', type: 'warning' },
  { label: '商务谈判', value: 'negotiating', type: 'warning' },
  { label: '已赢单', value: 'won', type: 'success' },
  { label: '已输单', value: 'lost', type: 'danger' },
  { label: '暂停', value: 'suspended', type: 'info' },
]

export const PRIORITY_OPTIONS = [
  { label: '低', value: 'low', type: 'info' },
  { label: '中', value: 'medium', type: 'warning' },
  { label: '高', value: 'high', type: 'danger' },
  { label: '紧急', value: 'urgent', type: 'danger' },
]

export const REQUIREMENT_TYPE_OPTIONS = [
  { label: '功能需求', value: 'functional' },
  { label: '技术需求', value: 'technical' },
  { label: '业务需求', value: 'business' },
  { label: '集成需求', value: 'integration' },
  { label: '安全需求', value: 'security' },
  { label: '其他', value: 'other' },
]

export const REQUIREMENT_STATUS_OPTIONS = [
  { label: '草稿', value: 'draft', type: 'info' },
  { label: '待分析', value: 'pending', type: 'warning' },
  { label: '分析中', value: 'analyzing', type: 'primary' },
  { label: '已评审', value: 'reviewed', type: 'success' },
  { label: '已确认', value: 'approved', type: 'success' },
  { label: '已拒绝', value: 'rejected', type: 'danger' },
]

export const DOC_TYPE_OPTIONS = [
  { label: '解决方案', value: 'proposal' },
  { label: '架构设计', value: 'architecture' },
  { label: '技术方案', value: 'technical' },
  { label: '实施方案', value: 'implementation' },
  { label: '培训方案', value: 'training' },
  { label: '其他', value: 'other' },
]

export const DOC_STATUS_OPTIONS = [
  { label: '草稿', value: 'draft', type: 'info' },
  { label: '评审中', value: 'reviewing', type: 'warning' },
  { label: '已通过', value: 'approved', type: 'success' },
  { label: '已驳回', value: 'rejected', type: 'danger' },
  { label: '终版', value: 'final', type: 'success' },
]

export const QUOTE_STATUS_OPTIONS = [
  { label: '草稿', value: 'draft', type: 'info' },
  { label: '内部评审', value: 'internal_review', type: 'warning' },
  { label: '待审批', value: 'pending_approval', type: 'warning' },
  { label: '已批准', value: 'approved', type: 'success' },
  { label: '已发送', value: 'sent', type: 'primary' },
  { label: '客户接受', value: 'accepted', type: 'success' },
  { label: '客户拒绝', value: 'rejected', type: 'danger' },
  { label: '已过期', value: 'expired', type: 'info' },
]

export const BIDDING_TYPE_OPTIONS = [
  { label: '公开招标', value: 'open' },
  { label: '邀请招标', value: 'invitation' },
  { label: '竞争性谈判', value: 'negotiation' },
  { label: '询价采购', value: 'inquiry' },
  { label: '单一来源', value: 'single' },
  { label: '其他', value: 'other' },
]

export const BIDDING_STATUS_OPTIONS = [
  { label: '准备中', value: 'preparing', type: 'info' },
  { label: '进行中', value: 'ongoing', type: 'primary' },
  { label: '已提交', value: 'submitted', type: 'warning' },
  { label: '评标中', value: 'evaluating', type: 'warning' },
  { label: '中标', value: 'won', type: 'success' },
  { label: '未中标', value: 'lost', type: 'danger' },
  { label: '已取消', value: 'cancelled', type: 'info' },
]

export const REVIEW_TYPE_OPTIONS = [
  { label: '需求评审', value: 'requirement' },
  { label: '方案评审', value: 'solution' },
  { label: '报价评审', value: 'quote' },
  { label: '投标评审', value: 'bid' },
  { label: '合同评审', value: 'contract' },
]

export const REVIEW_RESULT_OPTIONS = [
  { label: '待评审', value: 'pending', type: 'info' },
  { label: '通过', value: 'pass', type: 'success' },
  { label: '有条件通过', value: 'pass_with_comments', type: 'warning' },
  { label: '驳回', value: 'reject', type: 'danger' },
  { label: '需重新提交', value: 'resubmit', type: 'warning' },
]

export const MILESTONE_TYPE_OPTIONS = [
  { label: '需求确认', value: 'requirement' },
  { label: '方案提交', value: 'solution' },
  { label: '演示准备', value: 'demo' },
  { label: '报价提交', value: 'quote' },
  { label: '投标截止', value: 'bid' },
  { label: '合同签署', value: 'contract' },
  { label: '项目交付', value: 'delivery' },
  { label: '验收完成', value: 'acceptance' },
  { label: '回款完成', value: 'payment' },
  { label: '其他', value: 'other' },
]

export const DEADLINE_STATUS_OPTIONS = [
  { label: '待开始', value: 'pending', type: 'info' },
  { label: '进行中', value: 'in_progress', type: 'primary' },
  { label: '已完成', value: 'completed', type: 'success' },
  { label: '已延期', value: 'delayed', type: 'danger' },
  { label: '已取消', value: 'cancelled', type: 'info' },
]

export const WIN_LOSS_RESULT_OPTIONS = [
  { label: '赢单', value: 'won', type: 'success' },
  { label: '输单', value: 'lost', type: 'danger' },
  { label: '取消', value: 'cancelled', type: 'info' },
]

export const LOST_REASON_OPTIONS = [
  { label: '价格因素', value: 'price' },
  { label: '技术方案', value: 'technology' },
  { label: '客户关系', value: 'relationship' },
  { label: '竞争对手', value: 'competitor' },
  { label: '预算问题', value: 'budget' },
  { label: '时间进度', value: 'schedule' },
  { label: '需求变更', value: 'requirement' },
  { label: '其他', value: 'other' },
]

export const ACTION_OPTIONS = [
  { label: '创建', value: 'create' },
  { label: '更新', value: 'update' },
  { label: '删除', value: 'delete' },
  { label: '评审', value: 'review' },
  { label: '审批', value: 'approve' },
  { label: '提交', value: 'submit' },
  { label: '状态变更', value: 'status_change' },
  { label: '评论', value: 'comment' },
  { label: '文件上传', value: 'file_upload' },
  { label: '其他', value: 'other' },
]

export const getOptionLabel = (options: { label: string; value: string }[], value: string): string => {
  const option = options.find(o => o.value === value)
  return option?.label || value
}

export const getOptionType = (options: { label: string; value: string; type?: string }[], value: string): string => {
  const option = options.find(o => o.value === value)
  return option?.type || 'info'
}
