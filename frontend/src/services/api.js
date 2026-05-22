import axios from 'axios';

const API_URL = process.env.REACT_APP_API_URL || 'http://localhost:8000';

const api = axios.create({
  baseURL: API_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

// Add token to headers if it exists
api.interceptors.request.use(
  (config) => {
    const token = localStorage.getItem('token');
    if (token) {
      config.headers.Authorization = `Bearer ${token}`;
    }
    return config;
  },
  (error) => Promise.reject(error)
);

// Auth APIs
export const authAPI = {
  register: (email, username, password) =>
    api.post('/api/auth/register', { email, username, password }),
  login: (email, password) =>
    api.post('/api/auth/login', { email, password }),
};

// Transaction APIs
export const transactionAPI = {
  getAll: (skip = 0, limit = 50) =>
    api.get(`/api/transactions/`, { params: { skip, limit } }),
  create: (transaction) =>
    api.post('/api/transactions/', transaction),
  update: (id, transaction) =>
    api.put(`/api/transactions/${id}`, transaction),
  delete: (id) =>
    api.delete(`/api/transactions/${id}`),
};

// Dashboard APIs
export const dashboardAPI = {
  getSummary: () =>
    api.get('/api/dashboard/'),
};

export default api;
