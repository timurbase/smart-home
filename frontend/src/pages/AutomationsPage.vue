<script setup>
import { ref, onMounted } from 'vue'
import automationService from '@/services/automationService'
import { useDeviceStore } from '@/stores/devices'
import { useRoomStore } from '@/stores/rooms'
import { getCategoryIcon, getCategoryColor } from '@/utils/formatters'
import { formatDateTime } from '@/utils/formatters'

const deviceStore = useDeviceStore()
const roomStore = useRoomStore()
const automations = ref([])
const dialog = ref(false)
const loading = ref(false)

const form = ref({
  name: '', triggerType: 'SENSOR', triggerDeviceId: null, triggerRoomId: null,
  condition: 'GT', triggerValue: 30, heatStatus: 'HOT,VERY_HOT', schedule: '',
  actionDeviceId: null, actionCommand: 'on', actionValue: null,
})

const conditions = [
  { title: 'Katta (>)', value: 'GT' },
  { title: 'Kichik (<)', value: 'LT' },
  { title: 'Teng (=)', value: 'EQ' },
  { title: 'Katta yoki teng (>=)', value: 'GTE' },
  { title: 'Kichik yoki teng (<=)', value: 'LTE' },
  { title: 'Ro\'yxatda bor', value: 'IN' },
]

const heatStatuses = [
  { title: 'Sovuq', value: 'COLD' },
  { title: 'Normal', value: 'NORMAL' },
  { title: 'Issiq', value: 'HOT' },
  { title: 'Juda issiq', value: 'VERY_HOT' },
  { title: 'Issiq yoki juda issiq', value: 'HOT,VERY_HOT' },
]

const heatConditions = [
  { title: 'Teng', value: 'EQ' },
  { title: 'Ro\'yxatda bor', value: 'IN' },
]

const commands = [
  { title: 'Yoqish', value: 'on' },
  { title: 'O\'chirish', value: 'off' },
  { title: 'Qiymat o\'rnatish', value: 'set' },
]

onMounted(async () => {
  loading.value = true
  try {
    await Promise.all([
      deviceStore.fetchDevices(),
      roomStore.fetchRooms(),
    ])
    const { data } = await automationService.getAll()
    automations.value = data.data
  } finally {
    loading.value = false
  }
})

async function createAutomation() {
  const { data } = await automationService.create(form.value)
  automations.value.unshift(data.data)
  dialog.value = false
}

async function toggleAutomation(id) {
  const { data } = await automationService.toggle(id)
  const idx = automations.value.findIndex((a) => a.id === id)
  if (idx !== -1) automations.value[idx].isActive = data.data.isActive
}

async function deleteAutomation(id) {
  if (!confirm('Stsenariyni o\'chirmoqchimisiz?')) return
  await automationService.remove(id)
  automations.value = automations.value.filter((a) => a.id !== id)
}
</script>

<template>
  <div>
    <div class="d-flex align-center justify-space-between mb-6">
      <div>
        <h1 class="text-h4 font-weight-bold">Avtomatlashtirish</h1>
        <p class="text-body-2 text-medium-emphasis mt-1">Stsenariylar va qoidalar</p>
      </div>
      <v-btn color="primary" prepend-icon="mdi-plus" @click="dialog = true">Stsenariy qo'shish</v-btn>
    </div>

    <v-row v-if="automations.length">
      <v-col v-for="auto in automations" :key="auto.id" cols="12" md="6">
        <v-card class="pa-4">
          <div class="d-flex align-center justify-space-between mb-3">
            <div class="d-flex align-center">
              <v-avatar color="accent" variant="tonal" size="40" class="mr-3">
                <v-icon>mdi-robot</v-icon>
              </v-avatar>
              <div>
                <div class="text-body-1 font-weight-medium">{{ auto.name }}</div>
                <div class="text-caption text-medium-emphasis">
                  {{ auto.triggerType === 'HEAT_STATUS' ? 'Issiqlik modeli' : auto.triggerType === 'SENSOR' ? 'Sensor trigger' : 'Jadval' }}
                </div>
              </div>
            </div>
            <div class="d-flex align-center gap-1">
              <v-switch :model-value="auto.isActive" color="primary" hide-details density="compact" @update:model-value="toggleAutomation(auto.id)" />
              <v-btn icon variant="text" size="small" color="error" @click="deleteAutomation(auto.id)">
                <v-icon size="18">mdi-delete</v-icon>
              </v-btn>
            </div>
          </div>

          <v-divider class="mb-3" />

          <div class="d-flex align-center gap-2 flex-wrap">
            <v-chip size="small" variant="tonal" v-if="auto.triggerDevice">
              <v-icon start size="14" :color="getCategoryColor(auto.triggerDevice.category)">
                {{ getCategoryIcon(auto.triggerDevice.category) }}
              </v-icon>
              {{ auto.triggerDevice.name }} {{ auto.condition }} {{ auto.triggerValue }}{{ auto.triggerDevice.unit || '' }}
            </v-chip>
            <v-chip size="small" variant="tonal" color="warning" v-else-if="auto.triggerRoom">
              <v-icon start size="14">mdi-home-thermometer</v-icon>
              {{ auto.triggerRoom.name }}: {{ auto.heatStatus }}
            </v-chip>
            <v-icon size="16">mdi-arrow-right</v-icon>
            <v-chip size="small" variant="tonal" color="secondary" v-if="auto.actionDevice">
              {{ auto.actionDevice.name }}: {{ auto.actionCommand }}
            </v-chip>
          </div>

          <div v-if="auto.lastTriggered" class="text-caption text-medium-emphasis mt-2">
            Oxirgi: {{ formatDateTime(auto.lastTriggered) }}
          </div>
        </v-card>
      </v-col>
    </v-row>

    <v-card v-else class="pa-12 text-center">
      <v-icon size="64">mdi-robot</v-icon>
      <h3 class="text-h6 mt-4">Stsenariylar topilmadi</h3>
      <p class="text-body-2 text-medium-emphasis mb-4">Avtomatlashtirish stsenariysi yarating</p>
      <v-btn color="primary" prepend-icon="mdi-plus" @click="dialog = true">Stsenariy qo'shish</v-btn>
    </v-card>

    <v-dialog v-model="dialog" max-width="600">
      <v-card class="pa-6">
        <v-card-title class="text-h6 font-weight-bold pa-0 mb-4">Yangi stsenariy</v-card-title>
        <v-form @submit.prevent="createAutomation">
          <v-text-field v-model="form.name" label="Stsenariy nomi" required class="mb-2" />
          <v-select
            v-model="form.triggerType"
            label="Trigger turi"
            :items="[
              {title:'Sensor',value:'SENSOR'},
              {title:'Issiqlik statusi',value:'HEAT_STATUS'},
              {title:'Jadval',value:'SCHEDULE'},
            ]"
            class="mb-2"
          />

          <template v-if="form.triggerType === 'SENSOR'">
            <v-select v-model="form.triggerDeviceId" label="Trigger sensor" :items="deviceStore.devices.filter(d => d.type === 'SENSOR')" item-title="name" item-value="id" class="mb-2" />
            <v-row class="mb-2">
              <v-col cols="6">
                <v-select v-model="form.condition" label="Shart" :items="conditions" />
              </v-col>
              <v-col cols="6">
                <v-text-field v-model.number="form.triggerValue" label="Qiymat" type="number" />
              </v-col>
            </v-row>
          </template>
          <template v-else-if="form.triggerType === 'HEAT_STATUS'">
            <v-select v-model="form.triggerRoomId" label="Xona" :items="roomStore.rooms" item-title="name" item-value="id" class="mb-2" />
            <v-row class="mb-2">
              <v-col cols="6">
                <v-select v-model="form.condition" label="Shart" :items="heatConditions" />
              </v-col>
              <v-col cols="6">
                <v-select v-model="form.heatStatus" label="Issiqlik statusi" :items="heatStatuses" />
              </v-col>
            </v-row>
          </template>
          <template v-else>
            <v-text-field v-model="form.schedule" label="Jadval (cron)" hint="Masalan: 0 22 * * * (har kuni 22:00)" class="mb-2" />
          </template>

          <v-divider class="my-3" />

          <v-select v-model="form.actionDeviceId" label="Boshqariladigan qurilma" :items="deviceStore.devices.filter(d => d.type === 'ACTUATOR')" item-title="name" item-value="id" class="mb-2" />
          <v-select v-model="form.actionCommand" label="Buyruq" :items="commands" class="mb-4" />

          <div class="d-flex justify-end gap-2">
            <v-btn variant="text" @click="dialog = false">Bekor qilish</v-btn>
            <v-btn type="submit" color="primary">Yaratish</v-btn>
          </div>
        </v-form>
      </v-card>
    </v-dialog>
  </div>
</template>
