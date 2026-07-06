import { apiClient, getApiBase } from './client'

export async function fetchSessions() {
  const { data } = await apiClient.get('/api/v1/chat/sessions')
  return data
}

export async function createSession(title: string) {
  const { data } = await apiClient.post('/api/v1/chat/sessions', { title })
  return data
}

export async function fetchMessages(sessionId: number) {
  const { data } = await apiClient.get(`/api/v1/chat/sessions/${sessionId}/messages`)
  return data
}

export async function renameSession(sessionId: number, title: string) {
  const { data } = await apiClient.patch(`/api/v1/chat/sessions/${sessionId}`, { title })
  return data
}

export async function deleteSession(sessionId: number) {
  const { data } = await apiClient.delete(`/api/v1/chat/sessions/${sessionId}`)
  return data
}

export async function streamChat(
  payload: { session_id?: number; message: string },
  onEvent: (event: string, data: Record<string, unknown>) => void
) {
  const token = localStorage.getItem('local-ai-token') || ''
  const response = await fetch(`${getApiBase()}/api/v1/chat/stream`, {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
      Authorization: `Bearer ${token}`
    },
    body: JSON.stringify(payload)
  })

  if (!response.ok || !response.body) {
    throw new Error('流式接口连接失败')
  }

  const reader = response.body.getReader()
  const decoder = new TextDecoder('utf-8')
  let buffer = ''

  while (true) {
    const { value, done } = await reader.read()
    if (done) break
    buffer += decoder.decode(value, { stream: true })
    const blocks = buffer.split('\n\n')
    buffer = blocks.pop() || ''

    blocks.forEach((block) => {
      const lines = block.split('\n')
      const event = lines.find((line) => line.startsWith('event:'))?.replace('event:', '').trim() || 'message'
      const dataLine = lines.find((line) => line.startsWith('data:'))?.replace('data:', '').trim()
      if (dataLine) {
        onEvent(event, JSON.parse(dataLine))
      }
    })
  }
}
