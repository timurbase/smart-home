import { defineStore } from 'pinia'
import { ref, computed } from 'vue'
import authService from '@/services/authService'
import { connectSocket, disconnectSocket } from '@/plugins/socket'

export const useAuthStore = defineStore('auth', () => {
  const user = ref(null)
  const token = ref(localStorage.getItem('token') || null)
  const loading = ref(false)

  const isAuthenticated = computed(() => !!token.value)
  const isAdmin = computed(() => user.value?.role === 'ADMIN')

  async function login(credentials) {
    loading.value = true
    try {
      const { data } = await authService.login(credentials)
      token.value = data.data.token
      user.value = data.data.user
      localStorage.setItem('token', data.data.token)
      connectSocket(data.data.token)
      return data
    } finally {
      loading.value = false
    }
  }

  async function register(userData) {
    loading.value = true
    try {
      const { data } = await authService.register(userData)
      token.value = data.data.token
      user.value = data.data.user
      localStorage.setItem('token', data.data.token)
      connectSocket(data.data.token)
      return data
    } finally {
      loading.value = false
    }
  }

  async function fetchUser() {
    if (!token.value) return
    try {
      const { data } = await authService.getMe()
      user.value = data.data
      connectSocket(token.value)
    } catch {
      logout()
    }
  }

  function logout() {
    user.value = null
    token.value = null
    localStorage.removeItem('token')
    disconnectSocket()
  }

  async function updateProfile(profileData) {
    const { data } = await authService.updateProfile(profileData)
    user.value = data.data
    return data
  }

  async function changePassword(passwordData) {
    const { data } = await authService.changePassword(passwordData)
    return data
  }

  return {
    user, token, loading, isAuthenticated, isAdmin,
    login, register, fetchUser, logout, updateProfile, changePassword,
  }
})
