import api from './api'

export default {
  getSummary: () => api.get('/heat/summary'),
  getRooms: () => api.get('/heat/rooms'),
  getRoom: (roomId) => api.get(`/heat/rooms/${roomId}`),
  getHistory: (params = {}) => api.get('/heat/history', { params }),
  recalculate: () => api.post('/heat/recalculate'),
}
