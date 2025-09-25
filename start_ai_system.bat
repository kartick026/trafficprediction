@echo off
echo ================================================================================
echo 🚦 AI TRAFFIC MANAGEMENT SYSTEM - WINDOWS LAUNCHER
echo ================================================================================
echo.
echo 🐍 Starting Python Backend + ⚛️ Next.js Frontend
echo 🌐 Real-time Traffic Data Streaming
echo.
echo ================================================================================
echo.

REM Check if Python is available
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ Python not found. Please install Python 3.8+ and try again.
    pause
    exit /b 1
)

REM Check if Node.js is available
node --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ Node.js not found. Please install Node.js 18+ and try again.
    pause
    exit /b 1
)

echo ✅ Python and Node.js found
echo.

REM Start the system
echo 🚀 Launching AI Traffic Management System...
python launch_system.py

if %errorlevel% neq 0 (
    echo.
    echo ❌ System launch failed. Please check the error messages above.
    echo.
    echo 📖 Troubleshooting:
    echo    1. Make sure Python and Node.js are installed
    echo    2. Check if ports 3000-3003 and 8765 are available
    echo    3. Install SUMO if you want to run traffic simulation
    echo.
    pause
)
