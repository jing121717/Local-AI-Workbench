import { defineStore } from 'pinia'
import { fetchMe, login, register } from '../api/auth'
import type { UserInfo } from '../types'

export const useAuthStore = defineStore('auth', {
  state: () => ({
    token: localStorage.getItem('local-ai-token') || '',
    user: null as UserInfo | null,
    loading: false
  }),
  getters: {
    isLoggedIn: (state) => Boolean(state.token)
  },
  actions: {
    async doLogin(username: string, password: string) {
      this.loading = true
      try {
        const data = await login(username, password)
        this.token = data.access_token
        localStorage.setItem('local-ai-token', data.access_token)
        await this.loadProfile()
      } finally {
        this.loading = false
      }
    },
    async doRegister(username: string, nickname: string, password: string) {
      this.loading = true
      try {
        const data = await register(username, nickname, password)
        this.token = data.access_token
        localStorage.setItem('local-ai-token', data.access_token)
        await this.loadProfile()
      } finally {
        this.loading = false
      }
    },
    async loadProfile() {
      if (!this.token) return
      this.user = await fetchMe()
    },
    logout() {
      this.token = ''
      this.user = null
      localStorage.removeItem('local-ai-token')
    }
  }
})
