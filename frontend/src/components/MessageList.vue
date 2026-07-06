<script setup lang="ts">
import MarkdownIt from 'markdown-it'
import type { ChatMessage } from '../types'

const md = new MarkdownIt({ breaks: true, linkify: true })

defineProps<{
  messages: ChatMessage[]
}>()
</script>

<template>
  <div class="message-list">
    <div v-for="(item, index) in messages" :key="index" class="message-item" :class="item.role">
      <div class="message-role">{{ item.role === 'user' ? '你' : 'AI' }}</div>
      <div class="message-body" v-html="md.render(item.content || '')"></div>
    </div>
  </div>
</template>
