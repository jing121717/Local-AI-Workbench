<script setup lang="ts">
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import { ElMessage } from 'element-plus'
import { useAuthStore } from '../stores/auth'

const authStore = useAuthStore()
const router = useRouter()
const form = ref({
  username: 'admin',
  nickname: '本地管理员',
  password: 'Admin@123456'
})

async function handleLogin() {
  try {
    await authStore.doLogin(form.value.username, form.value.password)
    ElMessage.success('登录成功')
    router.push('/chat')
  } catch (error) {
    ElMessage.warning('登录失败，尝试自动注册新账号')
    await authStore.doRegister(form.value.username, form.value.nickname, form.value.password)
    router.push('/chat')
  }
}
</script>

<template>
  <div class="login-page">
    <div class="login-card">
      <div class="brand-title">Local AI Workbench</div>
      <h1>一体化本地 AI 工作台</h1>
      <p>Web 端对话、RAG 知识库、JWT 鉴权、桌面端协同。</p>
      <el-form label-position="top">
        <el-form-item label="用户名">
          <el-input v-model="form.username" />
        </el-form-item>
        <el-form-item label="昵称">
          <el-input v-model="form.nickname" />
        </el-form-item>
        <el-form-item label="密码">
          <el-input v-model="form.password" type="password" show-password />
        </el-form-item>
        <el-button type="primary" class="full-width" :loading="authStore.loading" @click="handleLogin">
          登录 / 注册
        </el-button>
      </el-form>
    </div>
  </div>
</template>
