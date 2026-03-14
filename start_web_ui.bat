@echo off
title LLMUniversalFile Web UI Server
echo ======================================
echo  LLMUniversalFile Web UI 服务器启动器
echo ======================================
echo.
echo 正在启动现代Web界面服务器...
echo.
echo 服务器信息:
echo - 地址: http://localhost:5000
echo - Web界面: http://localhost:5000/
echo - 文件管理: http://localhost:5000/web/files
echo - 创建文件: http://localhost:5000/web/create
echo.
echo 按Ctrl+C停止服务器
echo.

cd /d "E:\AI_Workspace\GitHubProjects\LLMUniversalFile"
call ".venv\Scripts\activate.bat"

python api_server.py

pause