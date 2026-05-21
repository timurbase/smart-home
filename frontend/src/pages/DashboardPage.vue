<script setup>
import { onMounted } from 'vue'
import { useDashboardStore } from '@/stores/dashboard'
import { useDeviceStore } from '@/stores/devices'
import {
  getCategoryIcon,
  getCategoryColor,
  formatSensorValue,
  getHeatStatusColor,
  getHeatStatusName,
} from '@/utils/formatters'

const dashboardStore = useDashboardStore()
const deviceStore = useDeviceStore()

onMounted(() => {
  dashboardStore.fetchSummary()
  deviceStore.fetchDevices()
})
</script>

<template>
  <div>
    <div class="d-flex align-center mb-6">
      <div>
        <h1 class="text-h4 font-weight-bold">Dashboard</h1>
        <p class="text-body-2 text-medium-emphasis mt-1">Aqlli uy tizimining umumiy holati</p>
      </div>
    </div>

    <v-row v-if="dashboardStore.summary" class="mb-6">
      <v-col cols="12" sm="6" md="3">
        <v-card class="pa-4" color="primary" variant="tonal">
          <div class="d-flex align-center">
            <v-avatar color="primary" size="48" class="mr-4">
              <v-icon>mdi-floor-plan</v-icon>
            </v-avatar>
            <div>
              <div class="text-h4 font-weight-bold">{{ dashboardStore.summary.rooms }}</div>
              <div class="text-body-2 text-medium-emphasis">Xonalar</div>
            </div>
          </div>
        </v-card>
      </v-col>
      <v-col cols="12" sm="6" md="3">
        <v-card class="pa-4" color="secondary" variant="tonal">
          <div class="d-flex align-center">
            <v-avatar color="secondary" size="48" class="mr-4">
              <v-icon>mdi-devices</v-icon>
            </v-avatar>
            <div>
              <div class="text-h4 font-weight-bold">{{ dashboardStore.summary.devices.online }}</div>
              <div class="text-body-2 text-medium-emphasis">Aktiv qurilmalar</div>
            </div>
          </div>
        </v-card>
      </v-col>
      <v-col cols="12" sm="6" md="3">
        <v-card class="pa-4" color="accent" variant="tonal">
          <div class="d-flex align-center">
            <v-avatar color="accent" size="48" class="mr-4">
              <v-icon>mdi-robot</v-icon>
            </v-avatar>
            <div>
              <div class="text-h4 font-weight-bold">{{ dashboardStore.summary.activeAutomations }}</div>
              <div class="text-body-2 text-medium-emphasis">Stsenariylar</div>
            </div>
          </div>
        </v-card>
      </v-col>
      <v-col cols="12" sm="6" md="3">
        <v-card class="pa-4" color="warning" variant="tonal">
          <div class="d-flex align-center">
            <v-avatar color="warning" size="48" class="mr-4">
              <v-icon>mdi-bell</v-icon>
            </v-avatar>
            <div>
              <div class="text-h4 font-weight-bold">{{ dashboardStore.summary.unreadNotifications }}</div>
              <div class="text-body-2 text-medium-emphasis">Bildirishnomalar</div>
            </div>
          </div>
        </v-card>
      </v-col>
    </v-row>

    <v-row v-if="dashboardStore.summary?.heatSummary" class="mb-6">
      <v-col cols="12" md="4">
        <v-card class="pa-4 h-100" variant="tonal" :style="{ borderColor: getHeatStatusColor(dashboardStore.summary.heatSummary.overallStatus) }">
          <div class="d-flex align-center justify-space-between">
            <div>
              <div class="text-caption text-medium-emphasis mb-1">Umumiy harorat holati</div>
              <div class="text-h5 font-weight-bold" :style="{ color: getHeatStatusColor(dashboardStore.summary.heatSummary.overallStatus) }">
                {{ getHeatStatusName(dashboardStore.summary.heatSummary.overallStatus) }}
              </div>
            </div>
            <v-icon size="42" :color="getHeatStatusColor(dashboardStore.summary.heatSummary.overallStatus)">mdi-home-thermometer</v-icon>
          </div>
        </v-card>
      </v-col>
      <v-col cols="12" md="4">
        <v-card class="pa-4 h-100">
          <div class="text-caption text-medium-emphasis mb-1">O'rtacha model harorati</div>
          <div class="text-h4 font-weight-bold">
            {{ dashboardStore.summary.heatSummary.averageTemperature?.toFixed(1) }}°C
          </div>
          <div class="text-caption text-medium-emphasis">Sensor va issiqlik tarqalish modeli asosida</div>
        </v-card>
      </v-col>
      <v-col cols="12" md="4">
        <v-card class="pa-4 h-100">
          <div class="text-caption text-medium-emphasis mb-1">Eng issiq xona</div>
          <div class="text-h6 font-weight-bold">
            {{ dashboardStore.summary.heatSummary.hottestRoom?.roomName || '—' }}
          </div>
          <div class="text-body-2" :style="{ color: getHeatStatusColor(dashboardStore.summary.heatSummary.hottestRoom?.status) }">
            {{ dashboardStore.summary.heatSummary.hottestRoom?.simulatedTemp?.toFixed(1) || '—' }}°C ·
            {{ getHeatStatusName(dashboardStore.summary.heatSummary.hottestRoom?.status) }}
          </div>
        </v-card>
      </v-col>
    </v-row>

    <v-row v-if="dashboardStore.summary?.heatRooms?.length" class="mb-6">
      <v-col v-for="room in dashboardStore.summary.heatRooms" :key="room.roomId" cols="12" sm="6" md="4" lg="3">
        <v-card class="pa-4 h-100" :style="{ borderTop: `4px solid ${getHeatStatusColor(room.status)}` }">
          <div class="d-flex align-center justify-space-between mb-3">
            <div class="d-flex align-center">
              <v-icon class="mr-2" :color="getHeatStatusColor(room.status)">{{ room.roomIcon }}</v-icon>
              <span class="font-weight-medium">{{ room.roomName }}</span>
            </div>
            <v-chip size="small" :style="{ backgroundColor: `${getHeatStatusColor(room.status)}22`, color: getHeatStatusColor(room.status) }">
              {{ getHeatStatusName(room.status) }}
            </v-chip>
          </div>
          <div class="text-h5 font-weight-bold">{{ room.simulatedTemp.toFixed(1) }}°C</div>
          <div class="text-caption text-medium-emphasis">
            Me'yor: {{ room.comfortMin }}–{{ room.comfortMax }}°C
          </div>
        </v-card>
      </v-col>
    </v-row>

    <v-row>
      <v-col cols="12" lg="8">
        <v-card class="pa-4">
          <v-card-title class="text-h6 font-weight-bold pa-0 mb-4">
            <v-icon class="mr-2">mdi-gauge</v-icon>
            Sensorlar holati
          </v-card-title>
          <v-row v-if="dashboardStore.summary?.sensors?.length">
            <v-col
              v-for="sensor in dashboardStore.summary.sensors"
              :key="sensor.id"
              cols="12" sm="6" md="4"
            >
              <v-card variant="outlined" class="pa-3" rounded="lg">
                <div class="d-flex align-center mb-2">
                  <v-icon :color="getCategoryColor(sensor.category)" size="20" class="mr-2">
                    {{ getCategoryIcon(sensor.category) }}
                  </v-icon>
                  <span class="text-body-2 text-truncate">{{ sensor.name }}</span>
                </div>
                <div class="text-h5 font-weight-bold" :style="{ color: getCategoryColor(sensor.category) }">
                  {{ formatSensorValue(sensor.value, sensor.unit) }}
                </div>
                <div class="text-caption text-medium-emphasis">{{ sensor.room?.name }}</div>
              </v-card>
            </v-col>
          </v-row>
          <div v-else class="text-center text-medium-emphasis py-8">
            <v-icon size="48">mdi-gauge-empty</v-icon>
            <p class="mt-2">Sensor ma'lumotlari topilmadi</p>
          </div>
        </v-card>
      </v-col>

      <v-col cols="12" lg="4">
        <v-card class="pa-4">
          <v-card-title class="text-h6 font-weight-bold pa-0 mb-4">
            <v-icon class="mr-2">mdi-lightning-bolt</v-icon>
            Tezkor boshqaruv
          </v-card-title>
          <div v-if="deviceStore.devices.length">
            <template v-for="device in deviceStore.devices.filter(d => d.type === 'ACTUATOR').slice(0, 6)" :key="device.id">
              <div class="d-flex align-center justify-space-between py-2">
                <div class="d-flex align-center">
                  <v-icon size="20" :color="getCategoryColor(device.category)" class="mr-2">
                    {{ getCategoryIcon(device.category) }}
                  </v-icon>
                  <div>
                    <div class="text-body-2">{{ device.name }}</div>
                    <div class="text-caption text-medium-emphasis">{{ device.room?.name }}</div>
                  </div>
                </div>
                <v-switch
                  :model-value="device.valueBool"
                  color="primary"
                  hide-details
                  density="compact"
                  @update:model-value="deviceStore.controlDevice(device.id, $event ? 'on' : 'off')"
                />
              </div>
              <v-divider />
            </template>
          </div>
          <div v-else class="text-center text-medium-emphasis py-8">
            <v-icon size="48">mdi-devices</v-icon>
            <p class="mt-2">Qurilmalar topilmadi</p>
          </div>
        </v-card>
      </v-col>
    </v-row>
  </div>
</template>
