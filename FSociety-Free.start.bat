@echo off
chcp 65001 >nul
cd /d "%~dp0"
title FSociety Seller

if not exist configs\_main.cfg (
    echo.
    echo Нет настройки — сначала запустите FSociety-Free.setup.bat
    echo.
    pause
    exit /b 1
)

python -m pip install -r requirements.txt -q
python main.py
set CODE=%ERRORLEVEL%
echo.
pause
exit /b %CODE%
