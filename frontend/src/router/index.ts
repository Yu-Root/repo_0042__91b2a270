import { createRouter, createWebHistory } from 'vue-router'
import { useUserStore } from '@/stores/user'
import { ElMessage } from 'element-plus'

const router = createRouter({
  history: createWebHistory(),
  routes: [
    {
      path: '/login',
      name: 'Login',
      component: () => import('@/views/Login.vue'),
      meta: { public: true },
    },
    {
      path: '/',
      name: 'Layout',
      component: () => import('@/views/Layout.vue'),
      redirect: '/dashboard',
      children: [
        {
          path: 'dashboard',
          name: 'Dashboard',
          component: () => import('@/views/Dashboard.vue'),
          meta: { title: '数据概览', icon: 'DataLine' },
        },
        {
          path: 'customers',
          name: 'Customers',
          component: () => import('@/views/customers/Index.vue'),
          meta: { title: '客户管理', icon: 'User' },
        },
        {
          path: 'projects',
          name: 'Projects',
          component: () => import('@/views/projects/Index.vue'),
          meta: { title: '项目管理', icon: 'Folder' },
        },
        {
          path: 'projects/:id',
          name: 'ProjectDetail',
          component: () => import('@/views/projects/Detail.vue'),
          meta: { title: '项目详情', hidden: true },
        },
        {
          path: 'requirements',
          name: 'Requirements',
          component: () => import('@/views/requirements/Index.vue'),
          meta: { title: '需求管理', icon: 'DocumentChecked' },
        },
        {
          path: 'documents',
          name: 'Documents',
          component: () => import('@/views/documents/Index.vue'),
          meta: { title: '方案文档', icon: 'Document' },
        },
        {
          path: 'quotes',
          name: 'Quotes',
          component: () => import('@/views/quotes/Index.vue'),
          meta: { title: '报价管理', icon: 'Money' },
        },
        {
          path: 'biddings',
          name: 'Biddings',
          component: () => import('@/views/biddings/Index.vue'),
          meta: { title: '投标管理', icon: 'Trophy' },
        },
        {
          path: 'deadlines',
          name: 'Deadlines',
          component: () => import('@/views/deadlines/Index.vue'),
          meta: { title: '交付管理', icon: 'Calendar' },
        },
        {
          path: 'win-loss',
          name: 'WinLoss',
          component: () => import('@/views/winloss/Index.vue'),
          meta: { title: '赢输单统计', icon: 'TrendCharts' },
        },
        {
          path: 'activities',
          name: 'Activities',
          component: () => import('@/views/activities/Index.vue'),
          meta: { title: '活动日志', icon: 'Clock' },
        },
      ],
    },
    {
      path: '/:pathMatch(.*)*',
      redirect: '/',
    },
  ],
})

router.beforeEach((to, from, next) => {
  const userStore = useUserStore()
  
  if (to.meta.public) {
    next()
    return
  }
  
  if (!userStore.isLoggedIn) {
    ElMessage.warning('请先登录')
    next('/login')
    return
  }
  
  next()
})

export default router
