@echo off
chcp 65001 >nul
title Smart Home - To'xtatish

echo ========================================
echo   Smart Home - Loyihani to'xtatish
echo ========================================
echo.

echo Backend va Frontend jarayonlarini to'xtatish...
taskkill /FI "WindowTitle eq Smart Home - Backend*" /T /F >nul 2>&1
taskkill /FI "WindowTitle eq Smart Home - Frontend*" /T /F >nul 2>&1
taskkill /IM node.exe /F >nul 2>&1

echo.
echo ========================================
echo   Loyiha to'xtatildi!
echo ========================================
timeout /t 2 /nobreak >nul
