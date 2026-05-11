@echo off
chcp 65001 >nul
title Smart Home - Loyihani ishga tushirish

echo ========================================
echo   Smart Home Loyihasi
echo ========================================
echo.

REM Backend ishga tushirish
echo [1/2] Backend serveri ishga tushirilmoqda (port 3000)...
start "Smart Home - Backend" cmd /k "cd /d %~dp0backend && npm run dev"
timeout /t 4 /nobreak >nul

REM Frontend ishga tushirish
echo.
echo [2/2] Frontend ishga tushirilmoqda (port 5173)...
start "Smart Home - Frontend" cmd /k "cd /d %~dp0frontend && npm run dev"
timeout /t 5 /nobreak >nul

REM Brauzerni ochish
echo.
echo ========================================
echo   Loyiha ishga tushirildi!
echo ========================================
echo   Backend:  http://localhost:3000
echo   Frontend: http://localhost:5173
echo.
echo   Login:    demo@smarthome.uz
echo   Parol:    demo123
echo ========================================
echo.

start http://localhost:5173

echo Bu oynani yopish uchun istalgan tugmani bosing...
echo (Backend va Frontend alohida oynalarda ishlamoqda)
pause >nul
