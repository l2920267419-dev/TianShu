@echo off
chcp 936 >nul
cd /d "%~dp0"
title 天枢
if exist "天枢.exe" (
  start "" "天枢.exe"
  exit /b 0
)
echo.
echo   未找到 天枢.exe，尝试源码模式启动...
where python >nul 2>nul
if errorlevel 1 (
  echo   未找到 python，请先安装 Python 3，并勾选 Add Python to PATH。
  pause
  exit /b 1
)
python main.py
if errorlevel 1 (
  echo.
  echo   启动失败，请查看日志。
  echo   日志位置: %APPDATA%\ToolMatch\logs
  pause
)
exit /b 0