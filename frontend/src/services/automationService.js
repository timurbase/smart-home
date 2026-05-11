import api from './api'

export default {
  getAll: () => api.get('/automations'),
  create: (data) => api.post('/automations', data),
  update: (id, data) => api.put(`/automations/${id}`, data),
  remove: (id) => api.delete(`/automations/${id}`),
  toggle: (id) => api.post(`/automations/${id}/toggle`),
}
