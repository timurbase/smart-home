import { defineStore } from 'pinia'
import { ref } from 'vue'
import roomService from '@/services/roomService'

export const useRoomStore = defineStore('rooms', () => {
  const rooms = ref([])
  const currentRoom = ref(null)
  const loading = ref(false)

  async function fetchRooms() {
    loading.value = true
    try {
      const { data } = await roomService.getAll()
      rooms.value = data.data
    } finally {
      loading.value = false
    }
  }

  async function fetchRoom(id) {
    loading.value = true
    try {
      const { data } = await roomService.getById(id)
      currentRoom.value = data.data
      return data.data
    } finally {
      loading.value = false
    }
  }

  async function createRoom(roomData) {
    const { data } = await roomService.create(roomData)
    rooms.value.push(data.data)
    return data.data
  }

  async function updateRoom(id, roomData) {
    const { data } = await roomService.update(id, roomData)
    const idx = rooms.value.findIndex((r) => r.id === id)
    if (idx !== -1) rooms.value[idx] = data.data
    return data.data
  }

  async function removeRoom(id) {
    await roomService.remove(id)
    rooms.value = rooms.value.filter((r) => r.id !== id)
  }

  return { rooms, currentRoom, loading, fetchRooms, fetchRoom, createRoom, updateRoom, removeRoom }
})
