<script setup>
import { computed, onMounted, onUnmounted } from 'vue'
import { useRoute } from 'vue-router'
import { useRoomStore } from '@/stores/rooms'
import { useDeviceStore } from '@/stores/devices'
import { useHeatStore } from '@/stores/heat'
import { useSocket } from '@/composables/useSocket'
import {
  getCategoryIcon,
  getCategoryColor,
  getCategoryName,
  formatSensorValue,
  getHeatStatusColor,
  getHeatStatusName,
} from '@/utils/formatters'

const route = useRoute()
const roomStore = useRoomStore()
const deviceStore = useDeviceStore()
const heatStore = useHeatStore()
const { subscribeRoom, unsubscribeRoom } = useSocket()

const roomId = parseInt(route.params.id)
const roomHeat = computed(() => heatStore.rooms.find((room) => room.roomId === roomId))

onMounted(async () => {
  await roomStore.fetchRoom(roomId)
  await Promise.all([
    deviceStore.fetchDevices({ roomId }),
    heatStore.fetchHeatState(),
  ])
  subscribeRoom(roomId)
})

onUnmounted(() => unsubscribeRoom(roomId))

function handleControl(device, value) {
  const command = value ? 'on' : 'off'
  deviceStore.controlDevice(device.id, command)
}
</script>

<template>
  <div>
    <div class="d-flex align-center mb-6">
      <v-btn icon variant="text" to="/rooms" class="mr-2">
        <v-icon>mdi-arrow-left</v-icon>
      </v-btn>
      <div>
        <h1 class="text-h4 font-weight-bold">
          <v-icon class="mr-2" :size="32">{{ roomStore.currentRoom?.icon || 'mdi-home' }}</v-icon>
          {{ roomStore.currentRoom?.name || 'Yuklanmoqda...' }}
        </h1>
        <p class="text-body-2 text-medium-emphasis mt-1">
          {{ roomStore.currentRoom?.floor }}-qavat
          <span v-if="roomStore.currentRoom?.description"> - {{ roomStore.currentRoom.description }}</span>
        </p>
      </div>
    </div>

    <v-row v-if="roomHeat" class="mb-6">
      <v-col cols="12" md="4">
        <v-card class="pa-4 h-100" :style="{ borderTop: `4px solid ${getHeatStatusColor(roomHeat.status)}` }">
          <div class="text-caption text-medium-emphasis mb-1">Issiqlik holati</div>
          <div class="d-flex align-center justify-space-between">
            <div>
              <div class="text-h4 font-weight-bold">{{ roomHeat.simulatedTemp.toFixed(1) }}°C</div>
              <div :style="{ color: getHeatStatusColor(roomHeat.status) }">
                {{ getHeatStatusName(roomHeat.status) }}
              </div>
            </div>
            <v-icon size="44" :color="getHeatStatusColor(roomHeat.status)">mdi-home-thermometer</v-icon>
          </div>
        </v-card>
      </v-col>
      <v-col cols="12" md="4">
        <v-card class="pa-4 h-100">
          <div class="text-caption text-medium-emphasis mb-1">Me'yor oralig'i</div>
          <div class="text-h5 font-weight-bold">{{ roomHeat.comfortMin }}–{{ roomHeat.comfortMax }}°C</div>
          <div class="text-caption text-medium-emphasis">Kritik chegara: {{ roomHeat.criticalMax }}°C</div>
        </v-card>
      </v-col>
      <v-col cols="12" md="4">
        <v-card class="pa-4 h-100">
          <div class="text-caption text-medium-emphasis mb-1">Model omillari</div>
          <div class="text-body-2">Qo'shni xona ta'siri: {{ roomHeat.neighborEffect.toFixed(1) }}°C</div>
          <div class="text-body-2">Sovutish ta'siri: {{ roomHeat.coolingEffect.toFixed(1) }}°C</div>
          <div class="text-body-2">Isitish ta'siri: {{ roomHeat.heatingEffect.toFixed(1) }}°C</div>
        </v-card>
      </v-col>
    </v-row>

    <v-row v-if="deviceStore.devices.length">
      <v-col v-for="device in deviceStore.devices" :key="device.id" cols="12" sm="6" md="4">
        <v-card class="pa-4">
          <div class="d-flex align-center justify-space-between mb-3">
            <div class="d-flex align-center">
              <v-avatar :color="getCategoryColor(device.category)" variant="tonal" size="40" class="mr-3">
                <v-icon size="20">{{ getCategoryIcon(device.category) }}</v-icon>
              </v-avatar>
              <div>
                <div class="text-body-1 font-weight-medium">{{ device.name }}</div>
                <div class="text-caption text-medium-emphasis">{{ getCategoryName(device.category) }}</div>
              </div>
            </div>
            <v-chip :color="device.status === 'ONLINE' ? 'success' : 'error'" size="x-small" variant="tonal">
              {{ device.status === 'ONLINE' ? 'Online' : 'Offline' }}
            </v-chip>
          </div>

          <template v-if="device.type === 'SENSOR'">
            <div class="text-h4 font-weight-bold text-center my-4" :style="{ color: getCategoryColor(device.category) }">
              <template v-if="device.category === 'MOTION'">
                <v-icon :color="device.valueBool ? 'warning' : 'grey'" size="48">
                  {{ device.valueBool ? 'mdi-motion-sensor' : 'mdi-motion-sensor-off' }}
                </v-icon>
                <div class="text-body-2 mt-1">{{ device.valueBool ? 'Harakat aniqlandi' : 'Harakat yo\'q' }}</div>
              </template>
              <template v-else>
                {{ formatSensorValue(device.value, device.unit) }}
              </template>
            </div>
          </template>

          <template v-else>
            <div class="text-center my-4">
              <template v-if="device.category === 'THERMOSTAT'">
                <div class="text-h4 font-weight-bold" :style="{ color: getCategoryColor(device.category) }">
                  {{ device.value || 22 }}{{ device.unit }}
                </div>
                <v-slider
                  :model-value="device.value || 22"
                  :min="device.minValue || 16"
                  :max="device.maxValue || 30"
                  step="1"
                  color="info"
                  thumb-label
                  class="mt-2"
                  @end="deviceStore.controlDevice(device.id, 'set', $event)"
                />
              </template>
              <template v-else>
                <v-switch
                  :model-value="device.valueBool"
                  color="primary"
                  hide-details
                  inset
                  @update:model-value="handleControl(device, $event)"
                />
                <div class="text-body-2 mt-1">{{ device.valueBool ? 'Yoniq' : 'O\'chiq' }}</div>
              </template>
            </div>
          </template>
        </v-card>
      </v-col>
    </v-row>

    <v-card v-else-if="!roomStore.loading" class="pa-12 text-center">
      <v-icon size="64">mdi-devices</v-icon>
      <h3 class="text-h6 mt-4">Bu xonada qurilmalar yo'q</h3>
    </v-card>
  </div>
</template>
