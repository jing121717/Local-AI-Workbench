import { defineStore } from 'pinia'
import { createSession, deleteSession, fetchMessages, fetchSessions, renameSession, streamChat } from '../api/chat'
import type { ChatMessage, ChatSession } from '../types'

export const useChatStore = defineStore('chat', {
  state: () => ({
    sessions: [] as ChatSession[],
    messagesMap: {} as Record<number, ChatMessage[]>,
    currentSessionId: null as number | null,
    streaming: false,
    sources: [] as Record<string, unknown>[]
  }),
  getters: {
    currentMessages(state) {
      if (!state.currentSessionId) return []
      return state.messagesMap[state.currentSessionId] || []
    }
  },
  actions: {
    async loadSessions() {
      this.sessions = await fetchSessions()
      if (!this.currentSessionId && this.sessions.length > 0) {
        this.currentSessionId = this.sessions[0].id
      }
    },
    async newSession() {
      const session = await createSession('新会话')
      this.sessions.unshift(session)
      this.currentSessionId = session.id
      this.messagesMap[session.id] = []
    },
    async switchSession(sessionId: number) {
      this.currentSessionId = sessionId
      this.messagesMap[sessionId] = await fetchMessages(sessionId)
    },
    async renameCurrentSession(title: string) {
      if (!this.currentSessionId) return
      const updated = await renameSession(this.currentSessionId, title)
      const index = this.sessions.findIndex((item) => item.id === updated.id)
      if (index >= 0) this.sessions[index] = updated
    },
    async removeSession(sessionId: number) {
      await deleteSession(sessionId)
      this.sessions = this.sessions.filter((item) => item.id !== sessionId)
      delete this.messagesMap[sessionId]
      this.currentSessionId = this.sessions[0]?.id || null
    },
    async sendMessage(content: string) {
      const text = content.trim()
      if (!text) return
      if (!this.currentSessionId) {
        await this.newSession()
      }

      const sessionId = this.currentSessionId as number
      const assistantMessage: ChatMessage = { role: 'assistant', content: '' }
      const list = this.messagesMap[sessionId] || []
      list.push({ role: 'user', content: text }, assistantMessage)
      this.messagesMap[sessionId] = list
      this.streaming = true
      this.sources = []

      await streamChat({ session_id: sessionId, message: text }, (event, data) => {
        if (event === 'metadata' && data.session_id) {
          this.currentSessionId = Number(data.session_id)
          if (!this.messagesMap[this.currentSessionId]) {
            this.messagesMap[this.currentSessionId] = list
          }
        }
        if (event === 'token') {
          assistantMessage.content += String(data.content || '')
        }
        if (event === 'sources' || (event === 'metadata' && data.sources)) {
          this.sources = (data.sources as Record<string, unknown>[]) || []
        }
        if (event === 'done') {
          this.streaming = false
        }
      })

      this.streaming = false
      await this.loadSessions()
    }
  }
})
