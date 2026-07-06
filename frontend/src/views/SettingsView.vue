<script setup lang="ts">
import { ref } from 'vue'
import { ElMessage } from 'element-plus'
import { API_BASE_KEY } from '../api/client'
import { useAuthStore } from '../stores/auth'

const authStore = useAuthStore()
const apiBase = ref(localStorage.getItem(API_BASE_KEY) || 'http://127.0.0.1:8000')

function saveSettings() {
  localStorage.setItem(API_BASE_KEY, apiBase.value)
  ElMessage.success('配置已保存')
}
</script>

<template>
  <div class="page-shell single-column">
    <div class="content-panel settings-grid">
      <div class="settings-card">
        <h2>连接配置</h2>
        <el-form label-position="top">
          <el-form-item label="FastAPI 地址">
            <el-input v-model="apiBase" />
          </el-form-item>
          <el-button type="primary" @click="saveSettings">保存地址</el-button>
        </el-form>
      </div>

      <div class="settings-card">
        <h2>登录状态</h2>
        <p>当前用户：{{ authStore.user?.nickname || authStore.user?.username || '未登录' }}</p>
        <p>JWT：{{ authStore.token ? '已写入本地存储' : '未设置' }}</p>
        <el-button type="danger" plain @click="authStore.logout">退出登录</el-button>
      </div>

      <div class="settings-card">
        <h2>桌面端协同</h2>
        <p>PySide6 客户端复用同一套 FastAPI 接口，并支持 SQLite 本地缓存与离线回答。</p>
        <p>如需打包为 EXE，请执行根目录下的 PyInstaller 命令。</p>
      </div>
    </div>
  </div>
</template>
