<script setup lang="ts">
import { ref } from 'vue'
import { Promotion } from '@element-plus/icons-vue'

const value = ref('')
const emit = defineEmits<{
  send: [content: string]
}>()

function handleSend() {
  const text = value.value.trim()
  if (!text) return
  emit('send', text)
  value.value = ''
}
</script>

<template>
  <div class="composer-panel">
    <el-input
      v-model="value"
      type="textarea"
      :rows="4"
      placeholder="请输入问题，支持基于知识库进行 RAG 检索问答。"
      @keydown.ctrl.enter.prevent="handleSend"
    />
    <div class="composer-actions">
      <span>快捷键：`Ctrl + Enter` 发送</span>
      <el-button type="primary" @click="handleSend">
        <el-icon><Promotion /></el-icon>
        发送
      </el-button>
    </div>
  </div>
</template>
