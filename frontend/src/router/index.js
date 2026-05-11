import { createRouter, createWebHistory } from 'vue-router'
import { useAuthStore } from '@/stores/auth'

const routes = [
  {
    path: '/login',
    name: 'Login',
    component: () => import('@/pages/LoginPage.vue'),
    meta: { guest: true },
  },
  {
    path: '/register',
    name: 'Register',
    component: () => import('@/pages/RegisterPage.vue'),
    meta: { guest: true },
  },
  {
    path: '/',
    component: () => import('@/layouts/DefaultLayout.vue'),
    meta: { requiresAuth: true },
    children: [
      { path: '', name: 'Dashboard', component: () => import('@/pages/DashboardPage.vue') },
      { path: 'rooms', name: 'Rooms', component: () => import('@/pages/RoomsPage.vue') },
      { path: 'rooms/:id', name: 'RoomDetail', component: () => import('@/pages/RoomDetailPage.vue') },
      { path: 'devices', name: 'Devices', component: () => import('@/pages/DevicesPage.vue') },
      { path: 'analytics', name: 'Analytics', component: () => import('@/pages/AnalyticsPage.vue') },
      { path: 'automations', name: 'Automations', component: () => import('@/pages/AutomationsPage.vue') },
      { path: 'notifications', name: 'Notifications', component: () => import('@/pages/NotificationsPage.vue') },
      { path: 'settings', name: 'Settings', component: () => import('@/pages/SettingsPage.vue') },
      { path: 'profile', name: 'Profile', component: () => import('@/pages/ProfilePage.vue') },
    ],
  },
]

const router = createRouter({
  history: createWebHistory(),
  routes,
})

router.beforeEach(async (to) => {
  const authStore = useAuthStore()

  if (!authStore.user && authStore.token) {
    await authStore.fetchUser()
  }

  if (to.meta.requiresAuth && !authStore.isAuthenticated) {
    return { name: 'Login' }
  }
  if (to.meta.guest && authStore.isAuthenticated) {
    return { name: 'Dashboard' }
  }
})

export default router
