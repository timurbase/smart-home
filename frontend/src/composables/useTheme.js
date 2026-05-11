import { computed } from 'vue'
import { useTheme as useVuetifyTheme } from 'vuetify'
import { useAuthStore } from '@/stores/auth'

export function useTheme() {
  const vuetifyTheme = useVuetifyTheme()
  const authStore = useAuthStore()

  const isDark = computed(() => vuetifyTheme.global.current.value.dark)

  function toggleTheme() {
    const newTheme = isDark.value ? 'smartHomeLight' : 'smartHomeDark'
    vuetifyTheme.global.name.value = newTheme
    if (authStore.isAuthenticated) {
      authStore.updateProfile({ theme: isDark.value ? 'light' : 'dark' })
    }
  }

  function setTheme(theme) {
    vuetifyTheme.global.name.value = theme === 'light' ? 'smartHomeLight' : 'smartHomeDark'
  }

  return { isDark, toggleTheme, setTheme }
}
