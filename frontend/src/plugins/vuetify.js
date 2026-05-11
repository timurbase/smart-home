import 'vuetify/styles'
import '@mdi/font/css/materialdesignicons.css'
import { createVuetify } from 'vuetify'
import * as components from 'vuetify/components'
import * as directives from 'vuetify/directives'

const smartHomeDark = {
  dark: true,
  colors: {
    background: '#0a0e1a',
    surface: '#111827',
    'surface-bright': '#1a2332',
    'surface-variant': '#1e293b',
    primary: '#3b82f6',
    'primary-darken-1': '#2563eb',
    secondary: '#10b981',
    'secondary-darken-1': '#059669',
    accent: '#8b5cf6',
    error: '#ef4444',
    warning: '#f59e0b',
    info: '#06b6d4',
    success: '#22c55e',
    'on-background': '#e2e8f0',
    'on-surface': '#e2e8f0',
  },
}

const smartHomeLight = {
  dark: false,
  colors: {
    background: '#f1f5f9',
    surface: '#ffffff',
    'surface-bright': '#f8fafc',
    'surface-variant': '#e2e8f0',
    primary: '#2563eb',
    'primary-darken-1': '#1d4ed8',
    secondary: '#059669',
    'secondary-darken-1': '#047857',
    accent: '#7c3aed',
    error: '#dc2626',
    warning: '#d97706',
    info: '#0891b2',
    success: '#16a34a',
    'on-background': '#1e293b',
    'on-surface': '#1e293b',
  },
}

export default createVuetify({
  components,
  directives,
  theme: {
    defaultTheme: 'smartHomeDark',
    themes: {
      smartHomeDark,
      smartHomeLight,
    },
  },
  defaults: {
    VCard: { rounded: 'lg', elevation: 0 },
    VBtn: { rounded: 'lg' },
    VTextField: { variant: 'outlined', density: 'comfortable' },
    VSelect: { variant: 'outlined', density: 'comfortable' },
  },
})
