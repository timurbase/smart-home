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
    FAN: 'mdi-fan',
    HEATER: 'mdi-radiator',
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
    FAN: '#14b8a6',
    HEATER: '#f97316',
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
    FAN: 'Ventilyator',
    HEATER: 'Isitgich',
  }
  return names[category] || category
}

export function getHeatStatusColor(status) {
  const colors = {
    COLD: '#38bdf8',
    NORMAL: '#22c55e',
    HOT: '#f59e0b',
    VERY_HOT: '#ef4444',
  }
  return colors[status] || '#64748b'
}

export function getHeatStatusName(status) {
  const names = {
    COLD: 'Sovuq',
    NORMAL: 'Normal',
    HOT: 'Issiq',
    VERY_HOT: 'Juda issiq',
  }
  return names[status] || status
}
