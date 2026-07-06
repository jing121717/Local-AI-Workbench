<script setup lang="ts">
import { onMounted } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'
import SessionSidebar from '../components/SessionSidebar.vue'
import MessageList from '../components/MessageList.vue'
import ChatComposer from '../components/ChatComposer.vue'
import { useChatStore } from '../stores/chat'

const chatStore = useChatStore()

onMounted(async () => {
  await chatStore.loadSessions()
  if (chatStore.currentSessionId) {
    await chatStore.switchSession(chatStore.currentSessionId)
  }
})

async function handleSend(content: string) {
  try {
    await chatStore.sendMessage(content)
  } catch (error) {
    ElMessage.error('消息发送失败，请检查后端或模型状态')
  }
}

async function handleRemove(sessionId: number) {
  await ElMessageBox.confirm('确认删除该会话吗？', '提示', { type: 'warning' })
  await chatStore.removeSession(sessionId)
}
</script>

<template>
  <div class="page-shell">
    <SessionSidebar
      :sessions="chatStore.sessions"
      :current-session-id="chatStore.currentSessionId"
      @create="chatStore.newSession"
      @select="chatStore.switchSession"
      @remove="handleRemove"
    />
    <div class="content-panel">
      <div class="panel-title">
        <div>
          <h2>流式对话</h2>
          <p>支持 SSE 流式返回、知识库召回与多会话切换。</p>
        </div>
        <el-tag type="success" effect="dark">{{ chatStore.streaming ? '推理中' : '空闲' }}</el-tag>
      </div>

      <MessageList :messages="chatStore.currentMessages" />
      <div class="sources-panel" v-if="chatStore.sources.length">
        <h3>召回片段</h3>
        <el-tag v-for="(source, index) in chatStore.sources" :key="index" class="source-tag">
          {{ source.title || `片段 ${index + 1}` }}
        </el-tag>
      </div>
      <ChatComposer @send="handleSend" />
    </div>
  </div>
</template>
