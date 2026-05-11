import api from './api'

export default {
  getAll: (params) => api.get('/devices', { params }),
  getById: (id) => api.get(`/devices/${id}`),
  create: (data) => api.post('/devices', data),
  update: (id, data) => api.put(`/devices/${id}`, data),
  remove: (id) => api.delete(`/devices/${id}`),
  control: (id, data) => api.post(`/devices/${id}/control`, data),
}
