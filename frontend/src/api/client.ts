import axios from 'axios'

export const API_BASE_KEY = 'local-ai-api-base'

export function getApiBase() {
  return localStorage.getItem(API_BASE_KEY) || 'http://127.0.0.1:8000'
}

export const apiClient = axios.create({
  baseURL: getApiBase(),
  timeout: 30000
})

apiClient.interceptors.request.use((config) => {
  const token = localStorage.getItem('local-ai-token')
  config.baseURL = getApiBase()
  if (token) {
    config.headers.Authorization = `Bearer ${token}`
  }
  return config
})
