export interface User {
  id: number
  username: string
  first_name: string
  last_name: string
  email: string
}

export interface Customer {
  id: number
  name: string
  industry: string
  scale: string
  contact_name: string
  contact_phone: string
  contact_email: string
  address: string
  description: string
  created_at: string
  updated_at: string
  created_by: number
  created_by_name?: string
  project_count?: number
}

export interface Project {
  id: number
  name: string
  customer: number
  customer_name?: string
  description: string
  status: string
  priority: string
  expected_amount: number
  expected_close_date: string
  actual_close_date: string
  sales_manager: number
  sales_manager_name?: string
  presales_engineer: number
  presales_engineer_name?: string
  created_at: string
  updated_at: string
  requirement_count?: number
  document_count?: number
  quote_count?: number
  bidding_count?: number
}

export interface Requirement {
  id: number
  project: number
  project_name?: string
  title: string
  requirement_type: string
  description: string
  priority: number
  status: string
  attachment: string
  created_by: number
  created_by_name?: string
  assigned_to: number
  assigned_to_name?: string
  created_at: string
  updated_at: string
}

export interface SolutionDocument {
  id: number
  project: number
  project_name?: string
  title: string
  doc_type: string
  version: string
  content: string
  file: string
  status: string
  created_by: number
  created_by_name?: string
  created_at: string
  updated_at: string
}

export interface QuoteItem {
  id: number
  quote: number
  item_name: string
  description: string
  quantity: number
  unit: string
  unit_price: number
  total_price: number
  sort_order: number
}

export interface QuoteVersion {
  id: number
  project: number
  project_name?: string
  version_name: string
  version_number: number
  total_amount: number
  discount_amount: number
  final_amount: number
  valid_until: string
  status: string
  remark: string
  file: string
  created_by: number
  created_by_name?: string
  approved_by: number
  approved_by_name?: string
  approved_at: string
  created_at: string
  updated_at: string
  items?: QuoteItem[]
  item_count?: number
}

export interface BiddingTask {
  id: number
  project: number
  project_name?: string
  task_name: string
  bidding_type: string
  bidding_number: string
  purchaser: string
  agency: string
  publish_date: string
  deadline: string
  opening_date: string
  bond_amount: number
  bond_paid: boolean
  status: string
  bid_amount: number
  bid_file: string
  responsible_person: number
  responsible_person_name?: string
  team_members: number[]
  team_members_names?: string[]
  remark: string
  created_at: string
  updated_at: string
  days_until_deadline?: number
}

export interface ReviewComment {
  id: number
  review_type: string
  content_type: string
  object_id: number
  reviewer: number
  reviewer_name?: string
  result: string
  comment: string
  suggestions: string
  reviewed_at: string
}

export interface DeliveryDeadline {
  id: number
  project: number
  project_name?: string
  milestone_type: string
  title: string
  description: string
  planned_date: string
  actual_date: string
  reminder_days: number
  status: string
  responsible_person: number
  responsible_person_name?: string
  is_notified: boolean
  created_at: string
  updated_at: string
  days_remaining?: number
}

export interface WinLossRecord {
  id: number
  project: number
  project_name?: string
  customer_name?: string
  result: string
  final_amount: number
  competitor: string
  competitor_price: number
  lost_reason: string
  lost_reason_detail: string
  lessons_learned: string
  recorded_by: number
  recorded_by_name?: string
  recorded_at: string
}

export interface ActivityLog {
  id: number
  user: number
  user_name?: string
  action: string
  content_type: string
  object_id: number
  object_repr: string
  description: string
  created_at: string
}

export interface DashboardStats {
  total_projects: number
  active_projects: number
  won_projects: number
  lost_projects: number
  total_customers: number
  pending_requirements: number
  active_biddings: number
  upcoming_deadlines: number
  total_pipeline_amount: number
  won_amount: number
}

export interface ProjectStatusStat {
  status: string
  status_display: string
  count: number
  amount: number
}

export interface MonthlyTrend {
  month: string
  new_projects: number
  won_projects: number
  won_amount: number
}

export interface PaginatedResponse<T> {
  count: number
  next: string | null
  previous: string | null
  results: T[]
}
