@echo off
chcp 65001 >nul
cd /d "%~dp0"
title FSociety Seller — первичная настройка

echo.
echo === FSociety Seller — настройка ===
echo.
echo Сейчас откроется мастер в ЭТОМ окне:
echo   1. golden_key FunPay (32 символа, из cookie funpay.com)
echo   2. Токен бота от @BotFather
echo   3. Пароль для входа в панель Telegram-бота
echo   4. Прокси (Enter — пропустить)
echo.

python -m pip install -r requirements.txt -q
if errorlevel 1 (
    echo [ОШИБКА] pip install не удался
    pause
    exit /b 1
)

if exist configs\_main.cfg (
    echo.
    echo Конфиг уже есть: configs\_main.cfg
    echo Чтобы настроить заново — удалите этот файл и запустите setup снова.
    echo Для запуска бота используйте FSociety-Free.start.bat
    echo.
    pause
    exit /b 0
)

python main.py
set CODE=%ERRORLEVEL%
echo.
if %CODE% EQU 0 (
    echo Готово. Теперь запустите FSociety-Free.start.bat
) else (
    echo Код выхода: %CODE%
)
echo.
pause
exit /b %CODE%
