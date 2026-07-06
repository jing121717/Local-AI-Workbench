# Local AI Workbench - 一键启动脚本 (PowerShell)
# 适用于 Windows 系统

$ErrorActionPreference = "Stop"

Write-Host "========================================" -ForegroundColor Cyan
Write-Host " Local AI Workbench - 一键启动" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# 检查是否在项目根目录
if (-not (Test-Path "requirements.txt")) {
    Write-Host "错误: 请在项目根目录运行此脚本" -ForegroundColor Red
    Read-Host "按回车键退出"
    exit 1
}

# 检查虚拟环境
if (-not (Test-Path ".venv")) {
    Write-Host "未找到虚拟环境，正在创建..." -ForegroundColor Yellow
    python -m venv .venv
}

# 激活虚拟环境
$venvActivate = ".venv\Scripts\Activate.ps1"
if (-not (Test-Path $venvActivate)) {
    Write-Host "错误: 无法找到虚拟环境激活脚本" -ForegroundColor Red
    Read-Host "按回车键退出"
    exit 1
}

# 复制环境配置文件
if (-not (Test-Path ".env")) {
    Write-Host "复制环境配置文件..." -ForegroundColor Yellow
    Copy-Item "env.example" ".env"
}

# 初始化数据库
Write-Host "初始化数据库..." -ForegroundColor Green
& $venvActivate
python backend\init_db.py

Write-Host ""
Write-Host "========================================" -ForegroundColor Cyan
Write-Host " 启动服务中..." -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# 启动后端（后台进程）
Write-Host "[后端] 正在启动..." -ForegroundColor Green
$backendJob = Start-Job -ScriptBlock {
    param($workDir)
    Set-Location $workDir
    & ".venv\Scripts\Activate.ps1"
    uvicorn backend.app.main:app --host 0.0.0.0 --port 8000 --reload
} -ArgumentList $PWD.Path

# 等待一下让后端启动
Start-Sleep -Seconds 3

# 启动前端（后台进程）
Write-Host "[前端] 正在启动..." -ForegroundColor Green
$frontendJob = Start-Job -ScriptBlock {
    param($workDir)
    Set-Location "$workDir\frontend"
    npm run dev
} -ArgumentList $PWD.Path

Write-Host ""
Write-Host "========================================" -ForegroundColor Green
Write-Host " 服务已启动！" -ForegroundColor Green
Write-Host "========================================" -ForegroundColor Green
Write-Host ""
Write-Host "  后端 API:   http://localhost:8000" -ForegroundColor White
Write-Host "  API 文档:   http://localhost:8000/docs" -ForegroundColor White
Write-Host "  Web 前端:   http://localhost:5173" -ForegroundColor White
Write-Host ""
Write-Host "========================================" -ForegroundColor Cyan
Write-Host " 按 Ctrl+C 停止所有服务" -ForegroundColor Yellow
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# 监听作业输出
try {
    while ($true) {
        # 获取后端输出
        $backendOutput = Receive-Job -Job $backendJob
        if ($backendOutput) {
            Write-Host "[后端] $backendOutput" -ForegroundColor DarkGray
        }
        
        # 获取前端输出
        $frontendOutput = Receive-Job -Job $frontendJob
        if ($frontendOutput) {
            Write-Host "[前端] $frontendOutput" -ForegroundColor DarkGray
        }
        
        # 检查作业状态
        if (-not (Get-Job -Job $backendJob -ErrorAction SilentlyContinue) -or 
            -not (Get-Job -Job $frontendJob -ErrorAction SilentlyContinue)) {
            Write-Host ""
            Write-Host "警告: 某个服务已停止" -ForegroundColor Yellow
            break
        }
        
        Start-Sleep -Milliseconds 500
    }
} finally {
    # 清理作业
    Write-Host ""
    Write-Host "正在停止服务..." -ForegroundColor Yellow
    Stop-Job -Job $backendJob -ErrorAction SilentlyContinue
    Stop-Job -Job $frontendJob -ErrorAction SilentlyContinue
    Remove-Job -Job $backendJob -Force -ErrorAction SilentlyContinue
    Remove-Job -Job $frontendJob -Force -ErrorAction SilentlyContinue
    Write-Host "服务已停止" -ForegroundColor Green
}

Read-Host "按回车键退出"