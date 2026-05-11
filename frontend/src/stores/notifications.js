import { defineStore } from 'pinia'
import { ref, computed } from 'vue'
import notificationService from '@/services/notificationService'

export const useNotificationStore = defineStore('notifications', () => {
  const notifications = ref([])
  const unreadCount = ref(0)
  const loading = ref(false)

  const hasUnread = computed(() => unreadCount.value > 0)

  async function fetchNotifications() {
    loading.value = true
    try {
      const { data } = await notificationService.getAll()
      notifications.value = data.data.notifications
      unreadCount.value = data.data.unreadCount
    } finally {
      loading.value = false
    }
  }

  async function markAsRead(id) {
    await notificationService.markAsRead(id)
    const n = notifications.value.find((n) => n.id === id)
    if (n && !n.isRead) {
      n.isRead = true
      unreadCount.value = Math.max(0, unreadCount.value - 1)
    }
  }

  async function markAllAsRead() {
    await notificationService.markAllAsRead()
    notifications.value.forEach((n) => (n.isRead = true))
    unreadCount.value = 0
  }

  async function removeNotification(id) {
    const n = notifications.value.find((n) => n.id === id)
    await notificationService.remove(id)
    notifications.value = notifications.value.filter((n) => n.id !== id)
    if (n && !n.isRead) unreadCount.value = Math.max(0, unreadCount.value - 1)
  }

  function addFromSocket(notification) {
    notifications.value.unshift(notification)
    unreadCount.value++
  }

  return {
    notifications, unreadCount, loading, hasUnread,
    fetchNotifications, markAsRead, markAllAsRead, removeNotification, addFromSocket,
  }
})
