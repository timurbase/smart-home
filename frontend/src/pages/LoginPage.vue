<script setup>
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import { useAuthStore } from '@/stores/auth'

const router = useRouter()
const authStore = useAuthStore()

const form = ref({ email: '', password: '' })
const showPassword = ref(false)
const error = ref('')
const loading = ref(false)

async function handleLogin() {
  error.value = ''
  loading.value = true
  try {
    await authStore.login(form.value)
    router.push('/')
  } catch (err) {
    error.value = err.response?.data?.error || 'Kirish xatosi'
  } finally {
    loading.value = false
  }
}
</script>

<template>
  <v-container class="fill-height" fluid>
    <v-row justify="center" align="center">
      <v-col cols="12" sm="8" md="5" lg="4">
        <div class="text-center mb-8">
          <v-icon color="primary" size="64">mdi-home-lightning-bolt</v-icon>
          <h1 class="text-h4 font-weight-bold mt-4">Smart Home</h1>
          <p class="text-body-1 text-medium-emphasis mt-2">Aqlli uy boshqaruv tizimi</p>
        </div>

        <v-card class="pa-6 bg-surface" elevation="2" rounded="xl">
          <v-card-title class="text-h5 font-weight-bold text-center pb-2">Kirish</v-card-title>

          <v-alert v-if="error" type="error" variant="tonal" class="mb-4" closable @click:close="error = ''">
            {{ error }}
          </v-alert>

          <v-form @submit.prevent="handleLogin">
            <v-text-field
              v-model="form.email"
              label="Email"
              prepend-inner-icon="mdi-email-outline"
              type="email"
              required
              class="mb-2"
            />
            <v-text-field
              v-model="form.password"
              label="Parol"
              prepend-inner-icon="mdi-lock-outline"
              :type="showPassword ? 'text' : 'password'"
              :append-inner-icon="showPassword ? 'mdi-eye-off' : 'mdi-eye'"
              @click:append-inner="showPassword = !showPassword"
              required
              class="mb-4"
            />
            <v-btn type="submit" color="primary" block size="large" :loading="loading" rounded="lg">
              Kirish
            </v-btn>
          </v-form>

          <div class="text-center mt-4">
            <span class="text-medium-emphasis">Hisobingiz yo'qmi? </span>
            <router-link to="/register" class="text-primary text-decoration-none font-weight-medium">
              Ro'yxatdan o'ting
            </router-link>
          </div>

          <v-divider class="my-4" />
          <div class="text-center text-caption text-medium-emphasis">
            Demo: demo@smarthome.uz / demo123
          </div>
        </v-card>
      </v-col>
    </v-row>
  </v-container>
</template>
