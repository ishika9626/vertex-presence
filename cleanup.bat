@echo off
echo Cleaning up incompatible files...
if exist "tailwind.config.ts" (
    del /f /q "tailwind.config.ts"
    echo Removed tailwind.config.ts
)
if exist "test-run.bat" (
    del /f /q "test-run.bat"
    echo Removed test-run.bat
)
echo Done!
timeout /t 2 /nobreak >nul
