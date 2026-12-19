@echo off
chcp 65001 >nul
cd /d E:/projects/meerkatai-octop
set OCTOP_HOME=E:/projects/meerkatai-octop/.octop-dev
set PYTHONUTF8=1
set OCTOP_CHAPTER_GATE_ENABLED=1
echo [round-31 后端] 启动中... 保持本窗口开着（关窗=后端停）
E:/projects/meerkatai-octop/.venv/Scripts/octop.exe run
pause
