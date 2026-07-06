<script setup lang="ts">
import { onMounted } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { ChatDotRound, Document, Setting, SwitchButton } from '@element-plus/icons-vue'
import { useAuthStore } from './stores/auth'
import AppLogo from './components/AppLogo.vue'

const route = useRoute()
const router = useRouter()
const authStore = useAuthStore()

onMounted(() => {
  if (authStore.token) {
    authStore.loadProfile()
  }
})

function logout() {
  authStore.logout()
  router.push('/login')
}
</script>

<template>
  <router-view v-if="route.path === '/login'" />
  <div v-else class="app-layout">
    <aside class="app-aside">
      <div class="aside-brand">
        <div class="logo-wrapper">
          <AppLogo />
        </div>
        <div class="brand-text">
          <h1>智能 AI 工作台</h1>
          <p>Web + FastAPI + PySide6</p>
        </div>
      </div>

      <el-menu :default-active="route.path" router class="aside-menu">
        <el-menu-item index="/chat">
          <el-icon><ChatDotRound /></el-icon>
          对话工作台
        </el-menu-item>
        <el-menu-item index="/knowledge">
          <el-icon><Document /></el-icon>
          PDF 知识库
        </el-menu-item>
        <el-menu-item index="/settings">
          <el-icon><Setting /></el-icon>
          系统设置
        </el-menu-item>
      </el-menu>

      <button class="logout-btn" @click="logout">
        <el-icon><SwitchButton /></el-icon>
        退出登录
      </button>
    </aside>

    <main class="app-main">
      <router-view />
    </main>
  </div>
</template>

<style scoped>
.logo-wrapper {
  width: 60px;
  height: 60px;
  margin-right: 12px;
}

.aside-brand {
  display: flex;
  align-items: center;
}
</style>
