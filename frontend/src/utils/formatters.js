export function formatDate(date) {
  return new Date(date).toLocaleDateString('uz-UZ', {
    year: 'numeric', month: 'short', day: 'numeric',
  })
}

export function formatDateTime(date) {
  return new Date(date).toLocaleString('uz-UZ', {
    year: 'numeric', month: 'short', day: 'numeric',
    hour: '2-digit', minute: '2-digit',
  })
}

export function formatTime(date) {
  return new Date(date).toLocaleTimeString('uz-UZ', {
    hour: '2-digit', minute: '2-digit',
  })
}

export function formatSensorValue(value, unit) {
  if (value == null) return '—'
  const num = typeof value === 'number' ? value : parseFloat(value)
  if (isNaN(num)) return '—'
  return `${num.toFixed(1)}${unit || ''}`
}

export function getCategoryIcon(category) {
  const icons = {
    TEMPERATURE: 'mdi-thermometer',
    HUMIDITY: 'mdi-water-percent',
    LIGHT: 'mdi-white-balance-sunny',
    MOTION: 'mdi-motion-sensor',
    RELAY: 'mdi-electric-switch',
    THERMOSTAT: 'mdi-thermostat',
  }
  return icons[category] || 'mdi-chip'
}

export function getCategoryColor(category) {
  const colors = {
    TEMPERATURE: '#ef4444',
    HUMIDITY: '#3b82f6',
    LIGHT: '#f59e0b',
    MOTION: '#8b5cf6',
    RELAY: '#10b981',
    THERMOSTAT: '#06b6d4',
  }
  return colors[category] || '#6b7280'
}

export function getCategoryName(category) {
  const names = {
    TEMPERATURE: 'Harorat',
    HUMIDITY: 'Namlik',
    LIGHT: 'Yorug\'lik',
    MOTION: 'Harakat',
    RELAY: 'Rele',
    THERMOSTAT: 'Termostat',
  }
  return names[category] || category
}
