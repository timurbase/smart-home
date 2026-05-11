<script setup>
import { ref } from 'vue'
import { useAuthStore } from '@/stores/auth'
import { useTheme } from '@/composables/useTheme'

const authStore = useAuthStore()
const { isDark, toggleTheme } = useTheme()

const language = ref(authStore.user?.language || 'uz')
const notificationsEnabled = ref(authStore.user?.notificationsEnabled ?? true)

async function saveSettings() {
  await authStore.updateProfile({
    language: language.value,
    notificationsEnabled: notificationsEnabled.value,
  })
}
</script>

<template>
  <div>
    <h1 class="text-h4 font-weight-bold mb-6">Sozlamalar</h1>

    <v-row>
      <v-col cols="12" md="6">
        <v-card class="pa-6">
          <h3 class="text-h6 font-weight-bold mb-4">Ko'rinish</h3>
          <div class="d-flex align-center justify-space-between mb-4">
            <div>
              <div class="text-body-1">Tungi rejim</div>
              <div class="text-caption text-medium-emphasis">Qorong'u tema</div>
            </div>
            <v-switch :model-value="isDark" color="primary" hide-details @update:model-value="toggleTheme" />
          </div>

          <v-select v-model="language" label="Til" :items="[{title:'O\'zbekcha',value:'uz'},{title:'English',value:'en'},{title:'Русский',value:'ru'}]" class="mb-4" />

          <div class="d-flex align-center justify-space-between mb-4">
            <div>
              <div class="text-body-1">Bildirishnomalar</div>
              <div class="text-caption text-medium-emphasis">In-app ogohlantirishlar</div>
            </div>
            <v-switch v-model="notificationsEnabled" color="primary" hide-details />
          </div>

          <v-btn color="primary" @click="saveSettings">Saqlash</v-btn>
        </v-card>
      </v-col>

      <v-col cols="12" md="6">
        <v-card class="pa-6">
          <h3 class="text-h6 font-weight-bold mb-4">Tizim haqida</h3>
          <v-table density="compact">
            <tbody>
              <tr><td class="text-medium-emphasis">Versiya</td><td>1.0.0</td></tr>
              <tr><td class="text-medium-emphasis">Frontend</td><td>Vue.js 3 + Vuetify 3</td></tr>
              <tr><td class="text-medium-emphasis">Backend</td><td>Node.js + Express.js</td></tr>
              <tr><td class="text-medium-emphasis">Database</td><td>PostgreSQL + Prisma</td></tr>
              <tr><td class="text-medium-emphasis">Real-time</td><td>Socket.io (WebSocket)</td></tr>
            </tbody>
          </v-table>
        </v-card>
      </v-col>
    </v-row>
  </div>
</template>
