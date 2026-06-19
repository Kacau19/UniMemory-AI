@echo off
title UniMemory File Server
cd /d "%~dp0"

echo.
echo   ========================================
echo     UniMemory v1 - File (文件级分析)
echo   ========================================
echo.

python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo   [错误] 找不到 Python
    pause
    exit /b 1
)

echo   [1/2] Python 已就绪

for /f "tokens=5" %%a in ('netstat -ano ^| findstr /R ":8081.*LISTENING" 2^>nul') do (
    echo         关闭旧进程 PID=%%a...
    taskkill /F /PID %%a >nul 2>&1
)
timeout /t 1 /nobreak >nul

echo   [2/2] 启动服务器 http://localhost:8081
echo.
echo   浏览器即将打开，按 Ctrl+C 可关闭服务器
echo   ========================================
echo.

start http://localhost:8081
python server.py
pause
