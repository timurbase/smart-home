<script setup>
import { ref, onMounted, watch } from 'vue'
import { Line } from 'vue-chartjs'
import { Chart as ChartJS, CategoryScale, LinearScale, PointElement, LineElement, Title, Tooltip, Legend, Filler } from 'chart.js'
import sensorService from '@/services/sensorService'
import { useDeviceStore } from '@/stores/devices'
import { getCategoryColor, getCategoryName } from '@/utils/formatters'

ChartJS.register(CategoryScale, LinearScale, PointElement, LineElement, Title, Tooltip, Legend, Filler)

const deviceStore = useDeviceStore()

const selectedDevice = ref(null)
const period = ref('24h')
const chartData = ref(null)
const stats = ref([])
const loading = ref(false)

const periods = [
  { title: '1 soat', value: '1h' },
  { title: '24 soat', value: '24h' },
  { title: '7 kun', value: '7d' },
  { title: '30 kun', value: '30d' },
]

const chartOptions = {
  responsive: true,
  maintainAspectRatio: false,
  interaction: { intersect: false, mode: 'index' },
  scales: {
    x: {
      grid: { color: 'rgba(255,255,255,0.06)' },
      ticks: { color: '#94a3b8', maxTicksLimit: 12 },
    },
    y: {
      grid: { color: 'rgba(255,255,255,0.06)' },
      ticks: { color: '#94a3b8' },
    },
  },
  plugins: {
    legend: { labels: { color: '#e2e8f0' } },
  },
}

onMounted(async () => {
  await deviceStore.fetchDevices({ category: undefined })
  const { data } = await sensorService.getStats()
  stats.value = data.data

  const sensors = deviceStore.devices.filter((d) => d.type === 'SENSOR')
  if (sensors.length > 0) {
    selectedDevice.value = sensors[0].id
  }
})

watch([selectedDevice, period], async () => {
  if (!selectedDevice.value) return
  loading.value = true
  try {
    const { data } = await sensorService.getData(selectedDevice.value, { period: period.value })
    const device = deviceStore.devices.find((d) => d.id === selectedDevice.value)
    const color = getCategoryColor(device?.category)

    chartData.value = {
      labels: data.data.map((d) => {
        const date = new Date(d.timestamp)
        return period.value === '1h' || period.value === '24h'
          ? date.toLocaleTimeString('uz-UZ', { hour: '2-digit', minute: '2-digit' })
          : date.toLocaleDateString('uz-UZ', { month: 'short', day: 'numeric' })
      }),
      datasets: [{
        label: `${device?.name || 'Sensor'} (${device?.unit || ''})`,
        data: data.data.map((d) => d.value),
        borderColor: color,
        backgroundColor: color + '20',
        fill: true,
        tension: 0.4,
        pointRadius: 0,
        pointHitRadius: 10,
      }],
    }
  } finally {
    loading.value = false
  }
})

async function exportCSV() {
  if (!selectedDevice.value) return
  const { data } = await sensorService.exportData(selectedDevice.value, { format: 'csv', period: period.value })
  const url = window.URL.createObjectURL(new Blob([data]))
  const a = document.createElement('a')
  a.href = url
  a.download = `sensor_${selectedDevice.value}_${period.value}.csv`
  a.click()
  window.URL.revokeObjectURL(url)
}
</script>

<template>
  <div>
    <div class="d-flex align-center justify-space-between mb-6">
      <div>
        <h1 class="text-h4 font-weight-bold">Tahlil</h1>
        <p class="text-body-2 text-medium-emphasis mt-1">Sensor ma'lumotlarining grafik tahlili</p>
      </div>
      <v-btn variant="outlined" prepend-icon="mdi-download" @click="exportCSV" :disabled="!selectedDevice">
        CSV yuklab olish
      </v-btn>
    </div>

    <v-row class="mb-6" v-if="stats.length">
      <v-col v-for="stat in stats.slice(0, 4)" :key="stat.device.id" cols="12" sm="6" md="3">
        <v-card class="pa-4">
          <div class="text-caption text-medium-emphasis mb-1">{{ stat.device.name }}</div>
          <div class="d-flex justify-space-between align-center">
            <div>
              <div class="text-caption">O'rtacha</div>
              <div class="text-h6 font-weight-bold" :style="{ color: getCategoryColor(stat.device.category) }">
                {{ stat.avg?.toFixed(1) || '—' }}{{ stat.device.unit }}
              </div>
            </div>
            <div class="text-right">
              <div class="text-caption text-info">Min: {{ stat.min?.toFixed(1) || '—' }}</div>
              <div class="text-caption text-error">Max: {{ stat.max?.toFixed(1) || '—' }}</div>
            </div>
          </div>
        </v-card>
      </v-col>
    </v-row>

    <v-card class="pa-4">
      <div class="d-flex align-center gap-4 mb-4 flex-wrap">
        <v-select
          v-model="selectedDevice"
          label="Sensor"
          :items="deviceStore.devices.filter(d => d.type === 'SENSOR')"
          item-title="name"
          item-value="id"
          hide-details
          style="max-width: 300px"
        />
        <v-btn-toggle v-model="period" mandatory variant="outlined" density="comfortable">
          <v-btn v-for="p in periods" :key="p.value" :value="p.value" size="small">{{ p.title }}</v-btn>
        </v-btn-toggle>
      </div>

      <div v-if="chartData" style="height: 400px">
        <Line :data="chartData" :options="chartOptions" />
      </div>
      <div v-else class="text-center text-medium-emphasis py-12">
        <v-progress-circular v-if="loading" indeterminate color="primary" />
        <template v-else>
          <v-icon size="64">mdi-chart-line</v-icon>
          <p class="mt-2">Sensor tanlang</p>
        </template>
      </div>
    </v-card>
  </div>
</template>
