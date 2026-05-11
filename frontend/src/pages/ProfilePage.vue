<script setup>
import { ref } from 'vue'
import { useAuthStore } from '@/stores/auth'

const authStore = useAuthStore()

const profileForm = ref({ name: authStore.user?.name || '' })
const passwordForm = ref({ currentPassword: '', newPassword: '' })
const showPasswords = ref(false)
const profileMsg = ref('')
const passwordMsg = ref('')
const profileError = ref('')
const passwordError = ref('')

async function updateProfile() {
  profileMsg.value = ''
  profileError.value = ''
  try {
    await authStore.updateProfile(profileForm.value)
    profileMsg.value = 'Profil yangilandi'
  } catch (err) {
    profileError.value = err.response?.data?.error || 'Xato'
  }
}

async function changePassword() {
  passwordMsg.value = ''
  passwordError.value = ''
  try {
    await authStore.changePassword(passwordForm.value)
    passwordMsg.value = 'Parol o\'zgartirildi'
    passwordForm.value = { currentPassword: '', newPassword: '' }
  } catch (err) {
    passwordError.value = err.response?.data?.error || 'Xato'
  }
}
</script>

<template>
  <div>
    <h1 class="text-h4 font-weight-bold mb-6">Profil</h1>

    <v-row>
      <v-col cols="12" md="6">
        <v-card class="pa-6">
          <div class="text-center mb-6">
            <v-avatar color="primary" size="80">
              <span class="text-h4">{{ authStore.user?.name?.charAt(0) || 'U' }}</span>
            </v-avatar>
            <h3 class="text-h6 mt-3">{{ authStore.user?.name }}</h3>
            <p class="text-body-2 text-medium-emphasis">{{ authStore.user?.email }}</p>
            <v-chip :color="authStore.isAdmin ? 'warning' : 'primary'" size="small" class="mt-1">
              {{ authStore.user?.role }}
            </v-chip>
          </div>

          <v-alert v-if="profileMsg" type="success" variant="tonal" class="mb-3">{{ profileMsg }}</v-alert>
          <v-alert v-if="profileError" type="error" variant="tonal" class="mb-3">{{ profileError }}</v-alert>

          <v-form @submit.prevent="updateProfile">
            <v-text-field v-model="profileForm.name" label="Ism" class="mb-4" />
            <v-btn type="submit" color="primary" block>Saqlash</v-btn>
          </v-form>
        </v-card>
      </v-col>

      <v-col cols="12" md="6">
        <v-card class="pa-6">
          <h3 class="text-h6 font-weight-bold mb-4">Parolni o'zgartirish</h3>

          <v-alert v-if="passwordMsg" type="success" variant="tonal" class="mb-3">{{ passwordMsg }}</v-alert>
          <v-alert v-if="passwordError" type="error" variant="tonal" class="mb-3">{{ passwordError }}</v-alert>

          <v-form @submit.prevent="changePassword">
            <v-text-field
              v-model="passwordForm.currentPassword"
              label="Joriy parol"
              :type="showPasswords ? 'text' : 'password'"
              class="mb-2"
            />
            <v-text-field
              v-model="passwordForm.newPassword"
              label="Yangi parol"
              :type="showPasswords ? 'text' : 'password'"
              :append-inner-icon="showPasswords ? 'mdi-eye-off' : 'mdi-eye'"
              @click:append-inner="showPasswords = !showPasswords"
              hint="Kamida 6 ta belgi"
              class="mb-4"
            />
            <v-btn type="submit" color="primary" block>Parolni o'zgartirish</v-btn>
          </v-form>
        </v-card>
      </v-col>
    </v-row>
  </div>
</template>
