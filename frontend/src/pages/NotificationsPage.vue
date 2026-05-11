<script setup>
import { onMounted } from 'vue'
import { useNotificationStore } from '@/stores/notifications'
import { formatDateTime } from '@/utils/formatters'

const notificationStore = useNotificationStore()

onMounted(() => notificationStore.fetchNotifications())

function getTypeIcon(type) {
  const icons = { WARNING: 'mdi-alert', INFO: 'mdi-information', ERROR: 'mdi-alert-circle', SUCCESS: 'mdi-check-circle' }
  return icons[type] || 'mdi-bell'
}

function getTypeColor(type) {
  const colors = { WARNING: 'warning', INFO: 'info', ERROR: 'error', SUCCESS: 'success' }
  return colors[type] || 'primary'
}
</script>

<template>
  <div>
    <div class="d-flex align-center justify-space-between mb-6">
      <div>
        <h1 class="text-h4 font-weight-bold">Bildirishnomalar</h1>
        <p class="text-body-2 text-medium-emphasis mt-1">Tizim ogohlantirishlari va xabarlari</p>
      </div>
      <v-btn v-if="notificationStore.hasUnread" variant="outlined" prepend-icon="mdi-check-all" @click="notificationStore.markAllAsRead()">
        Hammasini o'qilgan qilish
      </v-btn>
    </div>

    <v-card v-if="notificationStore.notifications.length">
      <v-list lines="two">
        <template v-for="(n, i) in notificationStore.notifications" :key="n.id">
          <v-list-item :class="{ 'bg-surface-variant': !n.isRead }" @click="notificationStore.markAsRead(n.id)">
            <template #prepend>
              <v-avatar :color="getTypeColor(n.type)" variant="tonal">
                <v-icon>{{ getTypeIcon(n.type) }}</v-icon>
              </v-avatar>
            </template>
            <v-list-item-title class="font-weight-medium">
              {{ n.title }}
              <v-chip v-if="!n.isRead" size="x-small" color="primary" class="ml-2">Yangi</v-chip>
            </v-list-item-title>
            <v-list-item-subtitle>{{ n.message }}</v-list-item-subtitle>
            <template #append>
              <div class="text-right">
                <div class="text-caption text-medium-emphasis">{{ formatDateTime(n.createdAt) }}</div>
                <v-btn icon variant="text" size="x-small" @click.stop="notificationStore.removeNotification(n.id)">
                  <v-icon size="16">mdi-close</v-icon>
                </v-btn>
              </div>
            </template>
          </v-list-item>
          <v-divider v-if="i < notificationStore.notifications.length - 1" />
        </template>
      </v-list>
    </v-card>

    <v-card v-else class="pa-12 text-center">
      <v-icon size="64">mdi-bell-off-outline</v-icon>
      <h3 class="text-h6 mt-4">Bildirishnomalar yo'q</h3>
    </v-card>
  </div>
</template>
