import { defineStore } from 'pinia'
import { ref } from 'vue'
import deviceService from '@/services/deviceService'

export const useDeviceStore = defineStore('devices', () => {
  const devices = ref([])
  const meta = ref({ total: 0, page: 1, limit: 20, totalPages: 0 })
  const loading = ref(false)

  async function fetchDevices(params = {}) {
    loading.value = true
    try {
      const { data } = await deviceService.getAll(params)
      devices.value = data.data
      meta.value = data.meta
    } finally {
      loading.value = false
    }
  }

  async function createDevice(deviceData) {
    const { data } = await deviceService.create(deviceData)
    devices.value.unshift(data.data)
    return data.data
  }

  async function updateDevice(id, deviceData) {
    const { data } = await deviceService.update(id, deviceData)
    const idx = devices.value.findIndex((d) => d.id === id)
    if (idx !== -1) devices.value[idx] = data.data
    return data.data
  }

  async function removeDevice(id) {
    await deviceService.remove(id)
    devices.value = devices.value.filter((d) => d.id !== id)
  }

  async function controlDevice(id, command, value) {
    const { data } = await deviceService.control(id, { command, value })
    const idx = devices.value.findIndex((d) => d.id === id)
    if (idx !== -1) devices.value[idx] = data.data
    return data.data
  }

  function updateDeviceFromSocket(payload) {
    const idx = devices.value.findIndex((d) => d.id === payload.deviceId)
    if (idx !== -1) {
      devices.value[idx] = {
        ...devices.value[idx],
        value: payload.value ?? devices.value[idx].value,
        valueBool: payload.valueBool ?? devices.value[idx].valueBool,
        status: payload.status ?? devices.value[idx].status,
      }
    }
  }

  function updateSensorFromSocket(payload) {
    const idx = devices.value.findIndex((d) => d.id === payload.deviceId)
    if (idx !== -1) {
      devices.value[idx] = {
        ...devices.value[idx],
        value: payload.value,
        valueBool: payload.valueBool ?? devices.value[idx].valueBool,
        lastSeen: payload.timestamp,
      }
    }
  }

  return {
    devices, meta, loading,
    fetchDevices, createDevice, updateDevice, removeDevice, controlDevice,
    updateDeviceFromSocket, updateSensorFromSocket,
  }
})
