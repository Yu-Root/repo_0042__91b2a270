import request from '@/utils/request'
import type {
  User, Customer, Project, Requirement, SolutionDocument,
  QuoteVersion, QuoteItem, BiddingTask, ReviewComment,
  DeliveryDeadline, WinLossRecord, ActivityLog,
  DashboardStats, ProjectStatusStat, MonthlyTrend,
  PaginatedResponse
} from '@/types'

export const authApi = {
  login: (username: string, password: string) =>
    request.post('/auth/login/', { username, password }),
}

export const userApi = {
  getList: (params?: Record<string, any>) =>
    request.get<PaginatedResponse<User>>('/users/', { params }),
  getDetail: (id: number) =>
    request.get<User>(`/users/${id}/`),
}

export const customerApi = {
  getList: (params?: Record<string, any>) =>
    request.get<PaginatedResponse<Customer>>('/customers/', { params }),
  getDetail: (id: number) =>
    request.get<Customer>(`/customers/${id}/`),
  create: (data: Partial<Customer>) =>
    request.post<Customer>('/customers/', data),
  update: (id: number, data: Partial<Customer>) =>
    request.put<Customer>(`/customers/${id}/`, data),
  delete: (id: number) =>
    request.delete(`/customers/${id}/`),
}

export const projectApi = {
  getList: (params?: Record<string, any>) =>
    request.get<PaginatedResponse<Project>>('/projects/', { params }),
  getDetail: (id: number) =>
    request.get<Project>(`/projects/${id}/`),
  create: (data: Partial<Project>) =>
    request.post<Project>('/projects/', data),
  update: (id: number, data: Partial<Project>) =>
    request.put<Project>(`/projects/${id}/`, data),
  delete: (id: number) =>
    request.delete(`/projects/${id}/`),
  changeStatus: (id: number, status: string) =>
    request.post(`/projects/${id}/change_status/`, { status }),
}

export const requirementApi = {
  getList: (params?: Record<string, any>) =>
    request.get<PaginatedResponse<Requirement>>('/requirements/', { params }),
  getDetail: (id: number) =>
    request.get<Requirement>(`/requirements/${id}/`),
  create: (data: Partial<Requirement>) =>
    request.post<Requirement>('/requirements/', data),
  update: (id: number, data: Partial<Requirement>) =>
    request.put<Requirement>(`/requirements/${id}/`, data),
  delete: (id: number) =>
    request.delete(`/requirements/${id}/`),
}

export const documentApi = {
  getList: (params?: Record<string, any>) =>
    request.get<PaginatedResponse<SolutionDocument>>('/documents/', { params }),
  getDetail: (id: number) =>
    request.get<SolutionDocument>(`/documents/${id}/`),
  create: (data: Partial<SolutionDocument>) =>
    request.post<SolutionDocument>('/documents/', data),
  update: (id: number, data: Partial<SolutionDocument>) =>
    request.put<SolutionDocument>(`/documents/${id}/`, data),
  delete: (id: number) =>
    request.delete(`/documents/${id}/`),
}

export const quoteApi = {
  getList: (params?: Record<string, any>) =>
    request.get<PaginatedResponse<QuoteVersion>>('/quotes/', { params }),
  getDetail: (id: number) =>
    request.get<QuoteVersion>(`/quotes/${id}/`),
  create: (data: Partial<QuoteVersion>) =>
    request.post<QuoteVersion>('/quotes/', data),
  update: (id: number, data: Partial<QuoteVersion>) =>
    request.put<QuoteVersion>(`/quotes/${id}/`, data),
  delete: (id: number) =>
    request.delete(`/quotes/${id}/`),
  approve: (id: number) =>
    request.post(`/quotes/${id}/approve/`),
  addItem: (id: number, data: Partial<QuoteItem>) =>
    request.post<QuoteItem>(`/quotes/${id}/add_item/`, data),
}

export const quoteItemApi = {
  getList: (params?: Record<string, any>) =>
    request.get<PaginatedResponse<QuoteItem>>('/quote-items/', { params }),
  create: (data: Partial<QuoteItem>) =>
    request.post<QuoteItem>('/quote-items/', data),
  update: (id: number, data: Partial<QuoteItem>) =>
    request.put<QuoteItem>(`/quote-items/${id}/`, data),
  delete: (id: number) =>
    request.delete(`/quote-items/${id}/`),
}

export const biddingApi = {
  getList: (params?: Record<string, any>) =>
    request.get<PaginatedResponse<BiddingTask>>('/biddings/', { params }),
  getDetail: (id: number) =>
    request.get<BiddingTask>(`/biddings/${id}/`),
  create: (data: Partial<BiddingTask>) =>
    request.post<BiddingTask>('/biddings/', data),
  update: (id: number, data: Partial<BiddingTask>) =>
    request.put<BiddingTask>(`/biddings/${id}/`, data),
  delete: (id: number) =>
    request.delete(`/biddings/${id}/`),
}

export const reviewApi = {
  getList: (params?: Record<string, any>) =>
    request.get<PaginatedResponse<ReviewComment>>('/reviews/', { params }),
  create: (data: Partial<ReviewComment>) =>
    request.post<ReviewComment>('/reviews/', data),
  delete: (id: number) =>
    request.delete(`/reviews/${id}/`),
}

export const deadlineApi = {
  getList: (params?: Record<string, any>) =>
    request.get<PaginatedResponse<DeliveryDeadline>>('/deadlines/', { params }),
  getDetail: (id: number) =>
    request.get<DeliveryDeadline>(`/deadlines/${id}/`),
  create: (data: Partial<DeliveryDeadline>) =>
    request.post<DeliveryDeadline>('/deadlines/', data),
  update: (id: number, data: Partial<DeliveryDeadline>) =>
    request.put<DeliveryDeadline>(`/deadlines/${id}/`, data),
  delete: (id: number) =>
    request.delete(`/deadlines/${id}/`),
}

export const winLossApi = {
  getList: (params?: Record<string, any>) =>
    request.get<PaginatedResponse<WinLossRecord>>('/win-loss/', { params }),
  getDetail: (id: number) =>
    request.get<WinLossRecord>(`/win-loss/${id}/`),
  create: (data: Partial<WinLossRecord>) =>
    request.post<WinLossRecord>('/win-loss/', data),
  update: (id: number, data: Partial<WinLossRecord>) =>
    request.put<WinLossRecord>(`/win-loss/${id}/`, data),
  delete: (id: number) =>
    request.delete(`/win-loss/${id}/`),
}

export const activityApi = {
  getList: (params?: Record<string, any>) =>
    request.get<PaginatedResponse<ActivityLog>>('/activities/', { params }),
}

export const dashboardApi = {
  getStats: () =>
    request.get<DashboardStats>('/dashboard/stats/'),
  getProjectStatusStats: () =>
    request.get<ProjectStatusStat[]>('/dashboard/project_status_stats/'),
  getMonthlyTrend: () =>
    request.get<MonthlyTrend[]>('/dashboard/monthly_trend/'),
  getRecentActivities: () =>
    request.get<ActivityLog[]>('/dashboard/recent_activities/'),
  getUpcomingTasks: () =>
    request.get<{
      deadlines: DeliveryDeadline[]
      biddings: BiddingTask[]
    }>('/dashboard/upcoming_tasks/'),
}
