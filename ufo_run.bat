@echo off
chcp 65001 >nul
title UFO 桌面自动化工具
echo.
echo ============================================================
echo   UFO 通用桌面自动化工具
echo ============================================================
echo.
echo 示例:
echo   打开记事本，输入 Hello World
echo   在浏览器搜索 Python 教程
echo   打开微信，给张三发送你好
echo   打开计算器
echo.
set /p task="请输入任务: "
if "%task%"=="" (
    echo 任务不能为空！
    pause
    exit /b
)
echo.
echo 正在执行: %task%
echo ============================================================
echo.
D:\Anaconda2020\envs\ufo\python.exe -X utf8 E:\ClaudeCode\UFO\ufo_auto.py "%task%"
echo.
echo ============================================================
pause
