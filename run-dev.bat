@echo off
cd /d "%~dp0"
title Attendance System

cls
echo ==========================================
echo   ATTENDANCE SYSTEM - STARTUP
echo ==========================================
echo.

REM Step 1: Remove incompatible files
echo [1/5] Cleaning incompatible files...
if exist "tailwind.config.ts" (
    del /f /q "tailwind.config.ts" 2>nul
)
if exist "test-run.bat" (
    del /f /q "test-run.bat" 2>nul
)
echo       Done
echo.

REM Step 2: Check Node.js
echo [2/5] Checking Node.js...
node --version >nul 2>&1
if errorlevel 1 (
    echo       ERROR: Node.js not found!
    echo       Please install from: https://nodejs.org/
    pause
    exit /b 1
)
echo       OK
echo.

REM Step 3: Check/Install dependencies
echo [3/5] Checking dependencies...
if not exist "node_modules" (
    echo       Installing... Please wait...
    pnpm install 2>nul || npm install
    if errorlevel 1 (
        echo       ERROR: Installation failed
        pause
        exit /b 1
    )
    echo       Installed
) else (
    echo       OK
)
echo.

REM Step 4: Clean build
echo [4/5] Cleaning build cache...
if exist ".next" (
    rd /s /q ".next" 2>nul
)
echo       Done
echo.

REM Step 5: Start server
echo [5/5] Starting server...
echo.
echo ==========================================
echo   SERVER STARTING
echo ==========================================
echo.
echo   URL: http://localhost:3000
echo.
echo   FIRST TIME? Follow these steps:
echo   1. Wait for "Ready" message below
echo   2. Open: http://localhost:3000/db-init
echo   3. Click "Initialize Database"
echo   4. Login with:
echo      - teacher1 / password123
echo      - student1 / password123
echo.
echo   Press Ctrl+C to stop
echo ==========================================
echo.

pnpm dev || npm run dev

pause

