<script setup lang="ts">
import { onMounted, ref } from 'vue'
import { ElMessage } from 'element-plus'
import { fetchDocuments, uploadPdf } from '../api/kb'
import type { KnowledgeDocument } from '../types'

const documents = ref<KnowledgeDocument[]>([])
const uploading = ref(false)

async function loadData() {
  documents.value = await fetchDocuments()
}

async function beforeUpload(file: File) {
  try {
    uploading.value = true
    await uploadPdf(file)
    ElMessage.success('PDF 已上传并完成索引')
    await loadData()
  } catch (error) {
    ElMessage.error('上传失败，请确认后端依赖已安装')
  } finally {
    uploading.value = false
  }
  return false
}

onMounted(loadData)
</script>

<template>
  <div class="page-shell single-column">
    <div class="content-panel">
      <div class="panel-title">
        <div>
          <h2>知识库管理</h2>
          <p>上传 PDF 文档，后端使用 LangChain + Chroma 构建向量索引。</p>
        </div>
        <el-upload :auto-upload="false" :show-file-list="false" accept=".pdf" :before-upload="beforeUpload">
          <el-button type="primary" :loading="uploading">上传 PDF</el-button>
        </el-upload>
      </div>

      <el-table :data="documents" class="table-panel">
        <el-table-column prop="title" label="标题" min-width="180" />
        <el-table-column prop="original_name" label="原文件名" min-width="180" />
        <el-table-column prop="status" label="状态" width="120" />
        <el-table-column prop="content_preview" label="内容预览" min-width="320" show-overflow-tooltip />
        <el-table-column prop="created_at" label="创建时间" min-width="180" />
      </el-table>
    </div>
  </div>
</template>
