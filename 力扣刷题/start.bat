@echo off
chcp 65001 >nul
cd /d "%~dp0"
where py >nul 2>nul && (py -3 app.py & goto :end)
where python >nul 2>nul && (python app.py & goto :end)
echo 没有找到 Python。请先安装 Python 3（https://www.python.org/downloads/ ，安装时勾选 Add Python to PATH）。
:end
pause
