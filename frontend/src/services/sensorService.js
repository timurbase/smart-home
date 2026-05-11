import api from './api'

export default {
  getData: (deviceId, params) => api.get(`/sensors/${deviceId}/data`, { params }),
  getLatest: (deviceId) => api.get(`/sensors/${deviceId}/latest`),
  getStats: () => api.get('/sensors/stats'),
  exportData: (deviceId, params) => api.get(`/sensors/${deviceId}/export`, { params, responseType: params.format === 'csv' ? 'blob' : 'json' }),
}
