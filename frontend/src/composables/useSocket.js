import { onMounted, onUnmounted } from 'vue'
import { getSocket } from '@/plugins/socket'
import { useDeviceStore } from '@/stores/devices'
import { useNotificationStore } from '@/stores/notifications'
import { useHeatStore } from '@/stores/heat'

export function useSocket() {
  const deviceStore = useDeviceStore()
  const notificationStore = useNotificationStore()
  const heatStore = useHeatStore()

  function setupListeners() {
    const socket = getSocket()
    if (!socket) return

    socket.on('sensor:data', (data) => {
      deviceStore.updateSensorFromSocket(data)
    })

    socket.on('device:status', (data) => {
      deviceStore.updateDeviceFromSocket(data)
    })

    socket.on('notification:new', (data) => {
      notificationStore.addFromSocket(data)
    })

    socket.on('heat:updated', (data) => {
      heatStore.updateFromSocket(data)
    })

    socket.on('heat:room-status', (data) => {
      heatStore.updateRoomFromSocket(data)
    })
  }

  function subscribeRoom(roomId) {
    const socket = getSocket()
    if (socket) socket.emit('room:subscribe', { roomId })
  }

  function unsubscribeRoom(roomId) {
    const socket = getSocket()
    if (socket) socket.emit('room:unsubscribe', { roomId })
  }

  onMounted(setupListeners)

  onUnmounted(() => {
    const socket = getSocket()
    if (socket) {
      socket.off('sensor:data')
      socket.off('device:status')
      socket.off('notification:new')
      socket.off('heat:updated')
      socket.off('heat:room-status')
    }
  })

  return { subscribeRoom, unsubscribeRoom }
}
