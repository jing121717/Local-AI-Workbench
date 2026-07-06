import { apiClient } from './client'

export async function fetchDocuments() {
  const { data } = await apiClient.get('/api/v1/knowledge/documents')
  return data
}

export async function uploadPdf(file: File) {
  const formData = new FormData()
  formData.append('file', file)
  const { data } = await apiClient.post('/api/v1/knowledge/upload', formData, {
    headers: { 'Content-Type': 'multipart/form-data' }
  })
  return data
}
