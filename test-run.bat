@echo off
cd /d "c:\Users\user\Desktop\attendance-system"

echo ========================================
echo Attendance System - Development Server
echo ========================================
echo.

echo [1/4] Checking environment...
node --version 2>nul || (echo ERROR: Node.js is not installed! && pause && exit /b 1)
pnpm --version 2>nul || npm --version 2>nul || (echo ERROR: No package manager found! && pause && exit /b 1)
echo Environment: OK
echo.

echo [2/4] Checking dependencies...
if not exist "node_modules" (
    echo Installing dependencies...
    pnpm install || npm install
) else (
    echo Dependencies: OK
)
echo.

echo [3/4] Cleaning build cache...
if exist ".next" (
    rd /s /q ".next" 2>nul
    echo Cleaned .next directory
)
echo.

echo [4/4] Starting development server...
echo Server will start on http://localhost:3000
echo Press Ctrl+C to stop the server
echo.
pnpm dev || npm run dev
