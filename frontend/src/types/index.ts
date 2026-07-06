export interface UserInfo {
  id: number
  username: string
  nickname: string
}

export interface ChatSession {
  id: number
  title: string
  created_at: string
  updated_at: string
}

export interface ChatMessage {
  id?: number
  role: 'user' | 'assistant'
  content: string
  created_at?: string
}

export interface KnowledgeDocument {
  id: number
  title: string
  original_name: string
  status: string
  content_preview: string
  created_at: string
}
