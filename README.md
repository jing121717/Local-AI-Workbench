# Local AI Workbench

一套一体化本地 AI 工作台全栈项目，包含 Web 网页端、FastAPI 后端服务和 PySide6 桌面 GUI 客户端。项目默认围绕本地 Qwen 大模型、LangChain、Chroma、MySQL、Redis 和 PDF 知识库问答场景进行设计。

## 项目介绍

- Web 端：使用 Vue 3 + TypeScript + Element Plus + Pinia 构建，支持 JWT 登录、SSE 流式对话、多会话管理与 PDF 知识库页面
- 后端：使用 FastAPI 分层实现认证、RAG 检索问答、限流、会话缓存、知识库管理和全局异常处理
- 桌面端：使用 PySide6 构建分栏 GUI，使用 QThread 避免模型推理与文件解析阻塞界面，支持离线模式和 SQLite 本地缓存
- 部署：附带 `Dockerfile`、`docker-compose.yml`、`requirements.txt`、`.gitignore`、启动脚本和 PyInstaller 打包命令

## 技术栈

- 前端：Vue 3、TypeScript、Vite、Element Plus、Pinia、Axios
- 后端：FastAPI、SQLAlchemy、LangChain、Chroma、Redis、MySQL、JWT、PyPDF
- 模型：Qwen 开源大模型、BGE 中文向量模型
- 桌面端：PySide6、QThread、SQLite、本地缓存
- 部署：Docker Compose、PyInstaller

## 功能清单

- JWT 登录鉴权
- SSE 流式对话
- 多会话管理
- PDF 上传与知识库索引
- LangChain + Chroma RAG 检索问答
- Redis 令牌桶限流与会话缓存预留
- MySQL 用户与知识库记录存储
- 全局异常捕获与跨域处理
- PySide6 桌面端三分区界面
- QThread 多线程处理聊天与 PDF 解析
- SQLite 本地消息与文档缓存
- 离线模式下本地文档问答回退
- 
## 本地启动步骤

## 📋 第一步：检查你的电脑有没有这些软件

在开始之前，请确保你的电脑已经安装了以下软件：

### 必需软件（必须安装）

1. **Python 3.8 或更高版本**
   - 下载地址：https://www.python.org/downloads/
   - 安装时**务必勾选** "Add Python to PATH"
   - 检查是否安装成功：打开终端输入 `python --version`

2. **Node.js 18 或更高版本**
   - 下载地址：https://nodejs.org/
   - 下载 LTS 长期支持版本
   - 检查是否安装成功：打开终端输入 `node --version`

### 可选软件（不影响基础运行）

- **Git**（如果你要从 GitHub 克隆代码）
- **Redis**（可选，用于分布式限流，没有也能用）
- **MySQL**（可选，默认用 SQLite 就够了）

---

## 🚀 第二步：快速开始（两种方式选一种）

### 方式一：Windows 用户推荐（最简单）

#### 1. 打开终端
- 按 `Win + R` 键
- 输入 `cmd` 回车（推荐用 cmd，不是 PowerShell）

#### 2. 进入项目目录
```cmd
cd D:\Local-AI-Workbench-main
```

#### 3. 安装所有依赖
```cmd
cd scripts
install_deps.bat
```

#### 4. 一键启动
```cmd
start_all.bat
```

#### 5. 打开浏览器访问
- 前端页面：http://localhost:5173
- 后端文档：http://localhost:8000/docs

---

### 方式二：手动启动（更可控，推荐给开发者）

#### 1. 安装后端依赖

**Windows (cmd):**
```cmd
cd D:\Local-AI-Workbench-main
python -m venv .venv
.venv\Scripts\activate.bat
pip install -r requirements.txt
copy env.example .env
python backend\init_db.py
```

**Windows (PowerShell):**
```powershell
cd D:\Local-AI-Workbench-main
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item env.example .env
python backend\init_db.py
```

**Linux/Mac:**
```bash
cd D:\Local-AI-Workbench-main
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp env.example .env
python backend/init_db.py
```

#### 2. 启动后端服务
```cmd
# 保持虚拟环境激活状态
uvicorn backend.app.main:app --host 0.0.0.0 --port 8000 --reload
```

#### 3. 新开一个终端，安装前端依赖
```cmd
cd D:\Local-AI-Workbench-main\frontend
npm install
```

#### 4. 启动前端服务
```cmd
npm run dev
```

#### 5. 打开浏览器访问
- 前端页面：http://localhost:5173
- 后端文档：http://localhost:8000/docs

---

## 🔐 默认登录账号

- **用户名**: `admin`
- **密码**: `Admin@123456`

---

## 📁 项目结构说明

```
local-ai-workbench/
├── backend/              # FastAPI 后端服务
│   ├── app/
│   │   ├── api/         # API 接口
│   │   ├── core/        # 配置、安全、限流
│   │   ├── db/          # 数据库
│   │   ├── models/      # 数据模型
│   │   ├── repositories/# 数据访问层
│   │   ├── schemas/     # 数据验证
│   │   └── services/    # 业务逻辑 + AI 服务
│   └── init_db.py       # 初始化数据库
├── frontend/            # Vue3 网页前端
│   ├── public/          # 静态资源
│   ├── src/
│   │   ├── api/         # API 调用
│   │   ├── components/  # Vue 组件
│   │   ├── stores/      # 状态管理
│   │   ├── views/       # 页面
│   │   ├── router/      # 路由
│   │   └── types/       # TypeScript 类型
│   └── package.json
├── gui/                 # PySide6 桌面端（可选）
├── scripts/             # 启动脚本
│   ├── install_deps.bat    # 安装依赖
│   ├── start_backend.bat   # 启动后端
│   ├── start_frontend.bat  # 启动前端
│   ├── start_all.bat       # 一键启动
│   ├── start_all.ps1       # PowerShell 版本
│   └── cleanup.bat         # 清理脚本（上传前用）
├── .env                 # 环境配置（从 env.example 复制）
├── env.example          # 环境配置示例
├── requirements.txt     # Python 依赖
└── README.md            # 这个文件
```

---

## ⚙️ 配置说明（一般不用改）

如果需要修改配置，编辑 `.env` 文件：

| 配置项 | 说明 | 默认值 |
|--------|------|--------|
| `DATABASE_URL` | 数据库连接 | `sqlite:///./local_ai_workbench.db` |
| `REDIS_URL` | Redis 连接（可选） | `redis://localhost:6379/0` |
| `QWEN_MODEL_NAME` | AI 模型名称 | `Qwen/Qwen2.5-1.5B-Instruct` |
| `MODEL_DEVICE` | 运行设备（cpu/cuda） | `cpu` |

**注意**：
- Redis 是可选的，没有安装也不影响使用
- 默认使用 SQLite，无需安装额外数据库
- 首次运行会自动下载 AI 模型，需要网络连接

---

## ❓ 常见问题

### 1. 提示 "python 不是内部或外部命令"
**解决方法**：重新安装 Python，安装时**务必勾选** "Add Python to PATH"

### 2. 提示 "npm 不是内部或外部命令"
**解决方法**：安装 Node.js，然后重启终端

### 3. PowerShell 运行脚本报错
**解决方法**：
- 改用 cmd 运行 `.bat` 文件
- 或者在 PowerShell 中加 `.\` 前缀：`.\install_deps.bat`

### 4. 端口被占用
**解决方法**：
- 检查是否有其他程序占用 8000 或 5173 端口
- 修改 `vite.config.ts` 或启动命令指定其他端口

### 5. 模型下载太慢
**解决方法**：
- 耐心等待（首次运行需要）
- 或者手动下载模型后修改 `.env` 中的模型路径

### 6. 后端启动报错
**解决方法**：
- 确保已激活虚拟环境
- 确保已运行 `python backend\init_db.py`
- 检查是否有 Python 依赖未安装

---

## 🛠️ 技术栈

- **前端**: Vue 3 + TypeScript + Vite + Element Plus + Pinia
- **后端**: FastAPI + SQLAlchemy + LangChain + Chroma
- **AI 模型**: Qwen (通义千问开源版) + BGE 向量模型
- **数据库**: SQLite (默认) / MySQL (可选)
- **缓存**: Redis (可选) / 本地内存

---

## 📝 功能特性

- ✅ JWT 登录鉴权
- ✅ SSE 流式对话
- ✅ 多会话管理
- ✅ PDF 上传与知识库
- ✅ RAG 检索问答
- ✅ 限流保护
- ✅ 跨域支持

---
