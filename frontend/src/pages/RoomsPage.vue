<script setup>
import { ref, onMounted } from 'vue'
import { useRoomStore } from '@/stores/rooms'
import { useHeatStore } from '@/stores/heat'
import { getCategoryIcon, getCategoryColor, getHeatStatusColor, getHeatStatusName } from '@/utils/formatters'

const roomStore = useRoomStore()
const heatStore = useHeatStore()
const dialog = ref(false)
const editingRoom = ref(null)
const form = ref({
  name: '', icon: 'mdi-home', floor: 1, description: '',
  area: null, volume: null, thermalCoeff: 0.12,
  comfortMin: 20, comfortMax: 26, criticalMax: 30,
})

const iconOptions = [
  'mdi-bed', 'mdi-sofa', 'mdi-silverware-fork-knife', 'mdi-shower',
  'mdi-tree', 'mdi-desk', 'mdi-garage', 'mdi-door', 'mdi-home',
]

onMounted(() => {
  roomStore.fetchRooms()
  heatStore.fetchHeatState()
})

function openCreate() {
  editingRoom.value = null
  form.value = {
    name: '', icon: 'mdi-home', floor: 1, description: '',
    area: null, volume: null, thermalCoeff: 0.12,
    comfortMin: 20, comfortMax: 26, criticalMax: 30,
  }
  dialog.value = true
}

function openEdit(room) {
  editingRoom.value = room
  form.value = {
    name: room.name,
    icon: room.icon,
    floor: room.floor,
    description: room.description || '',
    area: room.area,
    volume: room.volume,
    thermalCoeff: room.thermalCoeff,
    comfortMin: room.comfortMin,
    comfortMax: room.comfortMax,
    criticalMax: room.criticalMax,
  }
  dialog.value = true
}

async function saveRoom() {
  if (editingRoom.value) {
    await roomStore.updateRoom(editingRoom.value.id, form.value)
  } else {
    await roomStore.createRoom(form.value)
  }
  dialog.value = false
}

async function deleteRoom(id) {
  if (confirm('Xonani o\'chirmoqchimisiz?')) {
    await roomStore.removeRoom(id)
  }
}

function getOnlineCount(devices) {
  return devices?.filter((d) => d.status === 'ONLINE').length || 0
}

function getRoomHeat(roomId) {
  return heatStore.rooms.find((room) => room.roomId === roomId)
}
</script>

<template>
  <div>
    <div class="d-flex align-center justify-space-between mb-6">
      <div>
        <h1 class="text-h4 font-weight-bold">Xonalar</h1>
        <p class="text-body-2 text-medium-emphasis mt-1">Uyingiz xonalari va qurilmalari</p>
      </div>
      <v-btn color="primary" prepend-icon="mdi-plus" @click="openCreate">Xona qo'shish</v-btn>
    </div>

    <v-row v-if="roomStore.rooms.length">
      <v-col v-for="room in roomStore.rooms" :key="room.id" cols="12" sm="6" md="4" lg="3">
        <v-card
          class="pa-4 cursor-pointer h-100"
          :to="`/rooms/${room.id}`"
          :style="{ borderTop: `4px solid ${getHeatStatusColor(getRoomHeat(room.id)?.status)}` }"
          hover
        >
          <div class="d-flex align-center justify-space-between mb-3">
            <v-avatar color="primary" variant="tonal" size="48">
              <v-icon>{{ room.icon }}</v-icon>
            </v-avatar>
            <v-menu>
              <template #activator="{ props }">
                <v-btn v-bind="props" icon variant="text" size="small" @click.prevent>
                  <v-icon>mdi-dots-vertical</v-icon>
                </v-btn>
              </template>
              <v-list density="compact">
                <v-list-item @click.prevent="openEdit(room)">
                  <template #prepend><v-icon size="18">mdi-pencil</v-icon></template>
                  <v-list-item-title>Tahrirlash</v-list-item-title>
                </v-list-item>
                <v-list-item @click.prevent="deleteRoom(room.id)">
                  <template #prepend><v-icon size="18" color="error">mdi-delete</v-icon></template>
                  <v-list-item-title class="text-error">O'chirish</v-list-item-title>
                </v-list-item>
              </v-list>
            </v-menu>
          </div>

          <h3 class="text-h6 font-weight-bold mb-1">{{ room.name }}</h3>
          <p class="text-caption text-medium-emphasis mb-3">{{ room.floor }}-qavat</p>

          <div v-if="getRoomHeat(room.id)" class="mb-3">
            <div class="d-flex align-center justify-space-between">
              <div class="text-h5 font-weight-bold">
                {{ getRoomHeat(room.id).simulatedTemp.toFixed(1) }}°C
              </div>
              <v-chip size="small" :style="{ backgroundColor: `${getHeatStatusColor(getRoomHeat(room.id).status)}22`, color: getHeatStatusColor(getRoomHeat(room.id).status) }">
                {{ getHeatStatusName(getRoomHeat(room.id).status) }}
              </v-chip>
            </div>
            <div class="text-caption text-medium-emphasis">
              Me'yor: {{ getRoomHeat(room.id).comfortMin }}–{{ getRoomHeat(room.id).comfortMax }}°C
            </div>
          </div>

          <div class="d-flex align-center gap-2 flex-wrap">
            <v-chip size="small" variant="tonal" color="secondary">
              <v-icon start size="14">mdi-devices</v-icon>
              {{ room._count?.devices || 0 }} qurilma
            </v-chip>
            <v-chip size="small" variant="tonal" color="success">
              {{ getOnlineCount(room.devices) }} aktiv
            </v-chip>
          </div>

          <div v-if="room.devices?.length" class="mt-3 d-flex gap-1 flex-wrap">
            <v-chip
              v-for="device in room.devices.slice(0, 4)"
              :key="device.id"
              size="x-small"
              variant="outlined"
            >
              <v-icon start size="12" :color="getCategoryColor(device.category)">
                {{ getCategoryIcon(device.category) }}
              </v-icon>
              {{ device.value != null ? device.value : '' }}{{ device.unit || '' }}
            </v-chip>
          </div>
        </v-card>
      </v-col>
    </v-row>

    <v-card v-else class="pa-12 text-center">
      <v-icon size="64" color="primary" class="mb-4">mdi-floor-plan</v-icon>
      <h3 class="text-h6 mb-2">Xonalar topilmadi</h3>
      <p class="text-body-2 text-medium-emphasis mb-4">Birinchi xonangizni qo'shing</p>
      <v-btn color="primary" prepend-icon="mdi-plus" @click="openCreate">Xona qo'shish</v-btn>
    </v-card>

    <v-dialog v-model="dialog" max-width="500">
      <v-card class="pa-6">
        <v-card-title class="text-h6 font-weight-bold pa-0 mb-4">
          {{ editingRoom ? 'Xonani tahrirlash' : 'Yangi xona' }}
        </v-card-title>
        <v-form @submit.prevent="saveRoom">
          <v-text-field v-model="form.name" label="Xona nomi" required class="mb-2" />
          <v-select v-model="form.icon" label="Ikonka" :items="iconOptions" class="mb-2">
            <template #item="{ item, props }">
              <v-list-item v-bind="props">
                <template #prepend><v-icon class="mr-2">{{ item.value }}</v-icon></template>
              </v-list-item>
            </template>
            <template #selection="{ item }">
              <v-icon class="mr-2">{{ item.value }}</v-icon> {{ item.value }}
            </template>
          </v-select>
          <v-text-field v-model.number="form.floor" label="Qavat" type="number" min="1" max="10" class="mb-2" />
          <v-textarea v-model="form.description" label="Tavsif" rows="2" class="mb-4" />
          <v-row>
            <v-col cols="6">
              <v-text-field v-model.number="form.area" label="Maydon (m²)" type="number" min="1" />
            </v-col>
            <v-col cols="6">
              <v-text-field v-model.number="form.volume" label="Hajm (m³)" type="number" min="1" />
            </v-col>
            <v-col cols="6">
              <v-text-field v-model.number="form.comfortMin" label="Minimal me'yor (°C)" type="number" />
            </v-col>
            <v-col cols="6">
              <v-text-field v-model.number="form.comfortMax" label="Maksimal me'yor (°C)" type="number" />
            </v-col>
            <v-col cols="6">
              <v-text-field v-model.number="form.criticalMax" label="Kritik chegara (°C)" type="number" />
            </v-col>
            <v-col cols="6">
              <v-text-field v-model.number="form.thermalCoeff" label="Issiqlik koeff." type="number" step="0.01" />
            </v-col>
          </v-row>
          <div class="d-flex justify-end gap-2">
            <v-btn variant="text" @click="dialog = false">Bekor qilish</v-btn>
            <v-btn type="submit" color="primary">Saqlash</v-btn>
          </div>
        </v-form>
      </v-card>
    </v-dialog>
  </div>
</template>
