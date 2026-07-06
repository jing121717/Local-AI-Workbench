import { apiClient } from './client'

export async function login(username: string, password: string) {
  const { data } = await apiClient.post('/api/v1/auth/login', { username, password })
  return data
}

export async function register(username: string, nickname: string, password: string) {
  const { data } = await apiClient.post('/api/v1/auth/register', { username, nickname, password })
  return data
}

export async function fetchMe() {
  const { data } = await apiClient.get('/api/v1/auth/me')
  return data
}
