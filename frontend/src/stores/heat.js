import { defineStore } from 'pinia'
import { ref } from 'vue'
import heatService from '@/services/heatService'

export const useHeatStore = defineStore('heat', () => {
  const summary = ref(null)
  const rooms = ref([])
  const loading = ref(false)

  async function fetchHeatState() {
    loading.value = true
    try {
      const [{ data: summaryResponse }, { data: roomsResponse }] = await Promise.all([
        heatService.getSummary(),
        heatService.getRooms(),
      ])
      summary.value = summaryResponse.data
      rooms.value = roomsResponse.data
    } finally {
      loading.value = false
    }
  }

  async function recalculate() {
    const { data } = await heatService.recalculate()
    summary.value = data.data.summary
    rooms.value = data.data.rooms
  }

  function updateFromSocket(payload) {
    summary.value = payload.summary
    rooms.value = payload.rooms
  }

  function updateRoomFromSocket(roomState) {
    const idx = rooms.value.findIndex((room) => room.roomId === roomState.roomId)
    if (idx !== -1) {
      rooms.value[idx] = roomState
    } else {
      rooms.value.push(roomState)
    }
  }

  return {
    summary,
    rooms,
    loading,
    fetchHeatState,
    recalculate,
    updateFromSocket,
    updateRoomFromSocket,
  }
})
