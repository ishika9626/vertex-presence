@echo off
cd /d "%~dp0"

echo ========================================
echo Attendance System - Starting Services
echo ========================================
echo.

echo [1/3] Checking environment...
node --version >nul 2>&1 || (echo ERROR: Node.js is not installed! && pause && exit /b 1)
python --version >nul 2>&1 || py --version >nul 2>&1 || (echo WARNING: Python not found. Python server will not start.)
echo Environment: OK
echo.

echo [2/3] Checking dependencies...
if not exist "node_modules" (
    echo Installing Node dependencies...
    pnpm install 2>nul || npm install
)
echo Dependencies: OK
echo.

echo [3/3] Starting servers...
echo.
echo Starting Next.js frontend server...
start "Next.js Server" cmd /k "cd /d "%~dp0" && (pnpm dev || npm run dev)"
timeout /t 3 /nobreak >nul
echo.

REM Check if Python is available before trying to start the server
python --version >nul 2>&1 && (
    echo Starting Python headcount server...
    start "Python Headcount Server" cmd /k "cd /d "%~dp0" && python scripts\headcount_server.py"
) || (
    py --version >nul 2>&1 && (
        echo Starting Python headcount server...
        start "Python Headcount Server" cmd /k "cd /d "%~dp0" && py scripts\headcount_server.py"
    ) || (
        echo Python server skipped - Python not available
    )
)

echo.
echo ========================================
echo Servers are starting...
echo ========================================
echo Frontend: http://localhost:3000
echo Python API: http://localhost:8080
echo.
echo Press any key to exit (servers will continue running)...
pause >nul

