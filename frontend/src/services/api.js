import axios from 'axios';

const api = axios.create({
    baseURL: 'http://localhost:8000/api/v1',
    timeout: 5000
});

export const dashboardApi = {
    startAttack: (type, intensity) => api.post('/dashboard/simulation/start', { type, intensity }),
    stopAttack: () => api.post('/dashboard/simulation/stop'),
    getStatus: () => api.get('/dashboard/simulation/status'),
    getBlockedIPs: () => api.get('/blocked'),
    blockIP: (ip, reason) => api.post('/blocked', { ip, reason }),
    unblockIP: (ip) => api.delete(`/blocked/${ip}`),
    getAlerts: () => api.get('/alerts'),
    acknowledgeAlert: (id) => api.post(`/alerts/${id}/acknowledge`)
};

export default api;
