<script setup lang="ts">
import { Plus, Delete } from '@element-plus/icons-vue'
import type { ChatSession } from '../types'

defineProps<{
  sessions: ChatSession[]
  currentSessionId: number | null
}>()

const emit = defineEmits<{
  create: []
  select: [sessionId: number]
  remove: [sessionId: number]
}>()
</script>

<template>
  <div class="sidebar-panel">
    <div class="sidebar-header">
      <h3>会话列表</h3>
      <el-button type="primary" circle @click="emit('create')">
        <el-icon><Plus /></el-icon>
      </el-button>
    </div>
    <div class="session-list">
      <button
        v-for="session in sessions"
        :key="session.id"
        class="session-item"
        :class="{ active: currentSessionId === session.id }"
        @click="emit('select', session.id)"
      >
        <span>{{ session.title }}</span>
        <el-icon class="delete-icon" @click.stop="emit('remove', session.id)">
          <Delete />
        </el-icon>
      </button>
    </div>
  </div>
</template>
