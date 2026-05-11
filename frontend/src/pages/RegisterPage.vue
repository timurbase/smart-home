<script setup>
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import { useAuthStore } from '@/stores/auth'

const router = useRouter()
const authStore = useAuthStore()

const form = ref({ name: '', email: '', password: '' })
const showPassword = ref(false)
const error = ref('')
const loading = ref(false)

async function handleRegister() {
  error.value = ''
  loading.value = true
  try {
    await authStore.register(form.value)
    router.push('/')
  } catch (err) {
    error.value = err.response?.data?.error || 'Ro\'yxatdan o\'tish xatosi'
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
          <p class="text-body-1 text-medium-emphasis mt-2">Yangi hisob yarating</p>
        </div>

        <v-card class="pa-6 bg-surface" elevation="2" rounded="xl">
          <v-card-title class="text-h5 font-weight-bold text-center pb-2">Ro'yxatdan o'tish</v-card-title>

          <v-alert v-if="error" type="error" variant="tonal" class="mb-4" closable @click:close="error = ''">
            {{ error }}
          </v-alert>

          <v-form @submit.prevent="handleRegister">
            <v-text-field v-model="form.name" label="Ism" prepend-inner-icon="mdi-account-outline" required class="mb-2" />
            <v-text-field v-model="form.email" label="Email" prepend-inner-icon="mdi-email-outline" type="email" required class="mb-2" />
            <v-text-field
              v-model="form.password"
              label="Parol"
              prepend-inner-icon="mdi-lock-outline"
              :type="showPassword ? 'text' : 'password'"
              :append-inner-icon="showPassword ? 'mdi-eye-off' : 'mdi-eye'"
              @click:append-inner="showPassword = !showPassword"
              hint="Kamida 6 ta belgi"
              required
              class="mb-4"
            />
            <v-btn type="submit" color="primary" block size="large" :loading="loading" rounded="lg">
              Ro'yxatdan o'tish
            </v-btn>
          </v-form>

          <div class="text-center mt-4">
            <span class="text-medium-emphasis">Hisobingiz bormi? </span>
            <router-link to="/login" class="text-primary text-decoration-none font-weight-medium">
              Kirish
            </router-link>
          </div>
        </v-card>
      </v-col>
    </v-row>
  </v-container>
</template>
