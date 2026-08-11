import axios from 'axios';

const api = axios.create({
  baseURL: import.meta.env.VITE_API_URL || '',
  timeout: 60000,
});

// Attach token from localStorage on every request
api.interceptors.request.use(config => {
  const token = localStorage.getItem('ds_token');
  if (token) config.headers.Authorization = `Bearer ${token}`;
  return config;
});

// Unwrap error messages
api.interceptors.response.use(
  r => r,
  err => {
    const msg = err?.response?.data?.error || err.message || 'An error occurred.';
    return Promise.reject(new Error(msg));
  }
);

export default api;
