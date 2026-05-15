import axios from 'axios';

const API_BASE_URL = 'http://localhost:8000';

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

export const apiService = {
  // Health check
  healthCheck: async () => {
    const response = await api.get('/health');
    return response.data;
  },

  // Upload dataset
  uploadDataset: async (file) => {
    const formData = new FormData();
    formData.append('file', file);
    
    const response = await api.post('/api/upload', formData, {
      headers: {
        'Content-Type': 'multipart/form-data',
      },
    });
    return response.data;
  },

  // Get all records
  getRegistros: async (skip = 0, limit = 100, prioridad = null) => {
    const params = { skip, limit };
    if (prioridad) params.prioridad = prioridad;
    
    const response = await api.get('/api/registros', { params });
    return response.data;
  },

  // Get single record
  getRegistro: async (id) => {
    const response = await api.get(`/api/registros/${id}`);
    return response.data;
  },

  // Get statistics
  getEstadisticas: async () => {
    const response = await api.get('/api/estadisticas');
    return response.data;
  },

  // Classify manual record
  clasificarManual: async (registro) => {
    const response = await api.post('/api/clasificar', registro);
    return response.data;
  },

  // Export to CSV
  exportarCSV: async () => {
    const response = await api.get('/api/exportar/csv', {
      responseType: 'blob',
    });
    return response.data;
  },

  // Export to Excel
  exportarExcel: async () => {
    const response = await api.get('/api/exportar/excel', {
      responseType: 'blob',
    });
    return response.data;
  },

  // Get rules
  getReglas: async () => {
    const response = await api.get('/api/reglas');
    return response.data;
  },

  // Get audit log
  getAuditoria: async (limit = 100) => {
    const response = await api.get('/api/auditoria', { params: { limit } });
    return response.data;
  },
};

export default api;
