<script setup>
import { ref, onMounted, watch } from 'vue'
import { useDeviceStore } from '@/stores/devices'
import { useRoomStore } from '@/stores/rooms'
import { getCategoryIcon, getCategoryColor, getCategoryName, formatSensorValue } from '@/utils/formatters'

const deviceStore = useDeviceStore()
const roomStore = useRoomStore()

const filters = ref({ roomId: null, category: null, search: '' })
const dialog = ref(false)
const form = ref({ name: '', type: 'SENSOR', category: 'TEMPERATURE', unit: '°C', roomId: null })

const categories = [
  { title: 'Harorat', value: 'TEMPERATURE' },
  { title: 'Namlik', value: 'HUMIDITY' },
  { title: 'Yorug\'lik', value: 'LIGHT' },
  { title: 'Harakat', value: 'MOTION' },
  { title: 'Rele', value: 'RELAY' },
  { title: 'Termostat', value: 'THERMOSTAT' },
  { title: 'Ventilyator', value: 'FAN' },
  { title: 'Isitgich', value: 'HEATER' },
]

onMounted(() => {
  deviceStore.fetchDevices()
  roomStore.fetchRooms()
})

watch(filters, () => {
  const params = {}
  if (filters.value.roomId) params.roomId = filters.value.roomId
  if (filters.value.category) params.category = filters.value.category
  if (filters.value.search) params.search = filters.value.search
  deviceStore.fetchDevices(params)
}, { deep: true })

async function createDevice() {
  await deviceStore.createDevice(form.value)
  dialog.value = false
}

async function deleteDevice(id) {
  if (confirm('Qurilmani o\'chirmoqchimisiz?')) {
    await deviceStore.removeDevice(id)
  }
}
</script>

<template>
  <div>
    <div class="d-flex align-center justify-space-between mb-6">
      <div>
        <h1 class="text-h4 font-weight-bold">Qurilmalar</h1>
        <p class="text-body-2 text-medium-emphasis mt-1">Barcha sensorlar va aktuatorlar</p>
      </div>
      <v-btn color="primary" prepend-icon="mdi-plus" @click="dialog = true">Qurilma qo'shish</v-btn>
    </div>

    <v-card class="pa-4 mb-6">
      <v-row>
        <v-col cols="12" sm="4">
          <v-text-field v-model="filters.search" label="Qidirish" prepend-inner-icon="mdi-magnify" clearable hide-details />
        </v-col>
        <v-col cols="12" sm="4">
          <v-select v-model="filters.roomId" label="Xona" :items="roomStore.rooms" item-title="name" item-value="id" clearable hide-details />
        </v-col>
        <v-col cols="12" sm="4">
          <v-select v-model="filters.category" label="Kategoriya" :items="categories" clearable hide-details />
        </v-col>
      </v-row>
    </v-card>

    <v-row v-if="deviceStore.devices.length">
      <v-col v-for="device in deviceStore.devices" :key="device.id" cols="12" sm="6" md="4" lg="3">
        <v-card class="pa-4 h-100">
          <div class="d-flex align-center justify-space-between mb-2">
            <v-avatar :color="getCategoryColor(device.category)" variant="tonal" size="40">
              <v-icon size="20">{{ getCategoryIcon(device.category) }}</v-icon>
            </v-avatar>
            <div class="d-flex align-center gap-1">
              <v-chip :color="device.status === 'ONLINE' ? 'success' : 'error'" size="x-small" variant="tonal">
                {{ device.status === 'ONLINE' ? 'On' : 'Off' }}
              </v-chip>
              <v-btn icon variant="text" size="x-small" color="error" @click="deleteDevice(device.id)">
                <v-icon size="16">mdi-delete</v-icon>
              </v-btn>
            </div>
          </div>

          <h4 class="text-body-1 font-weight-medium">{{ device.name }}</h4>
          <div class="text-caption text-medium-emphasis mb-2">{{ device.room?.name }} - {{ getCategoryName(device.category) }}</div>

          <template v-if="device.type === 'SENSOR'">
            <div class="text-h5 font-weight-bold" :style="{ color: getCategoryColor(device.category) }">
              <template v-if="device.category === 'MOTION'">
                {{ device.valueBool ? 'Ha' : 'Yo\'q' }}
              </template>
              <template v-else>
                {{ formatSensorValue(device.value, device.unit) }}
              </template>
            </div>
          </template>
          <template v-else>
            <v-switch
              :model-value="device.valueBool"
              color="primary"
              hide-details
              density="compact"
              @update:model-value="deviceStore.controlDevice(device.id, $event ? 'on' : 'off')"
            />
          </template>
        </v-card>
      </v-col>
    </v-row>

    <v-card v-else class="pa-12 text-center">
      <v-icon size="64">mdi-devices</v-icon>
      <h3 class="text-h6 mt-4">Qurilmalar topilmadi</h3>
    </v-card>

    <v-dialog v-model="dialog" max-width="500">
      <v-card class="pa-6">
        <v-card-title class="text-h6 font-weight-bold pa-0 mb-4">Yangi qurilma</v-card-title>
        <v-form @submit.prevent="createDevice">
          <v-text-field v-model="form.name" label="Qurilma nomi" required class="mb-2" />
          <v-select v-model="form.type" label="Turi" :items="[{title:'Sensor',value:'SENSOR'},{title:'Aktuator',value:'ACTUATOR'}]" class="mb-2" />
          <v-select v-model="form.category" label="Kategoriya" :items="categories" class="mb-2" />
          <v-select v-model="form.roomId" label="Xona" :items="roomStore.rooms" item-title="name" item-value="id" required class="mb-2" />
          <v-text-field v-model="form.unit" label="O'lchov birligi" class="mb-4" />
          <div class="d-flex justify-end gap-2">
            <v-btn variant="text" @click="dialog = false">Bekor qilish</v-btn>
            <v-btn type="submit" color="primary">Qo'shish</v-btn>
          </div>
        </v-form>
      </v-card>
    </v-dialog>
  </div>
</template>
