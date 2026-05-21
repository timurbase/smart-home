<script setup>
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import { useAuthStore } from '@/stores/auth'
import { useNotificationStore } from '@/stores/notifications'
import { useTheme } from '@/composables/useTheme'
import { useSocket } from '@/composables/useSocket'

const router = useRouter()
const authStore = useAuthStore()
const notificationStore = useNotificationStore()
const { isDark, toggleTheme } = useTheme()

useSocket()

const drawer = ref(true)
const rail = ref(false)

const navItems = [
  { title: 'Dashboard', icon: 'mdi-view-dashboard', to: '/' },
  { title: 'Xonalar', icon: 'mdi-floor-plan', to: '/rooms' },
  { title: 'Qurilmalar', icon: 'mdi-devices', to: '/devices' },
  { title: 'Tahlil', icon: 'mdi-chart-line', to: '/analytics' },
  { title: 'Avtomatlashtirish', icon: 'mdi-robot', to: '/automations' },
  { title: 'Bildirishnomalar', icon: 'mdi-bell', to: '/notifications' },
  { title: 'Sozlamalar', icon: 'mdi-cog', to: '/settings' },
]

notificationStore.fetchNotifications()

function handleLogout() {
  authStore.logout()
  router.push('/login')
}
</script>

<template>
  <v-navigation-drawer v-model="drawer" :rail="rail" permanent class="bg-surface">
    <div class="d-flex align-center pa-4" style="height: 64px">
      <v-icon v-if="rail" color="primary" size="28">mdi-home-lightning-bolt</v-icon>
      <template v-else>
        <v-icon color="primary" size="28" class="mr-2">mdi-home-lightning-bolt</v-icon>
        <span class="text-h6 font-weight-bold">ThermoHome</span>
      </template>
    </div>

    <v-divider />

    <v-list nav density="comfortable" class="mt-2">
      <v-list-item
        v-for="item in navItems"
        :key="item.to"
        :to="item.to"
        :prepend-icon="item.icon"
        :title="item.title"
        rounded="lg"
        class="mx-2 mb-1"
        color="primary"
      >
        <template v-if="item.to === '/notifications' && notificationStore.hasUnread" #append>
          <v-badge :content="notificationStore.unreadCount" color="error" inline />
        </template>
      </v-list-item>
    </v-list>

    <template #append>
      <v-divider />
      <v-list-item
        :prepend-icon="rail ? 'mdi-chevron-right' : 'mdi-chevron-left'"
        :title="rail ? '' : 'Yig\'ish'"
        @click="rail = !rail"
        class="mx-2 my-2"
        rounded="lg"
      />
    </template>
  </v-navigation-drawer>

  <v-app-bar flat class="bg-surface px-4" style="border-bottom: 1px solid rgba(255,255,255,0.06)">
    <v-btn icon variant="text" @click="drawer = !drawer" class="d-lg-none">
      <v-icon>mdi-menu</v-icon>
    </v-btn>

    <v-spacer />

    <v-btn icon variant="text" @click="toggleTheme" class="mr-1">
      <v-icon>{{ isDark ? 'mdi-weather-sunny' : 'mdi-weather-night' }}</v-icon>
    </v-btn>

    <v-btn icon variant="text" class="mr-1" to="/notifications">
      <v-badge :content="notificationStore.unreadCount" :model-value="notificationStore.hasUnread" color="error">
        <v-icon>mdi-bell-outline</v-icon>
      </v-badge>
    </v-btn>

    <v-menu>
      <template #activator="{ props }">
        <v-btn v-bind="props" variant="text" class="text-none">
          <v-avatar size="32" color="primary" class="mr-2">
            <span class="text-body-2">{{ authStore.user?.name?.charAt(0) || 'U' }}</span>
          </v-avatar>
          <span class="d-none d-sm-inline">{{ authStore.user?.name }}</span>
          <v-icon end>mdi-chevron-down</v-icon>
        </v-btn>
      </template>
      <v-list density="compact" min-width="180">
        <v-list-item to="/profile" prepend-icon="mdi-account">
          <v-list-item-title>Profil</v-list-item-title>
        </v-list-item>
        <v-list-item to="/settings" prepend-icon="mdi-cog">
          <v-list-item-title>Sozlamalar</v-list-item-title>
        </v-list-item>
        <v-divider class="my-1" />
        <v-list-item prepend-icon="mdi-logout" @click="handleLogout">
          <v-list-item-title>Chiqish</v-list-item-title>
        </v-list-item>
      </v-list>
    </v-menu>
  </v-app-bar>

  <v-main>
    <v-container fluid class="pa-6">
      <router-view />
    </v-container>
  </v-main>
</template>
