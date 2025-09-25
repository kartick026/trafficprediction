@echo off
echo ================================================================================
echo 🚦 AI TRAFFIC MANAGEMENT SYSTEM - COMPLETE LAUNCHER
echo ================================================================================
echo 🐍 Python Backend: SUMO + WebSocket Server
echo ⚛️  Next.js Frontend: 3D Traffic Visualization
echo 🌐 Real-time Traffic Data Streaming
echo ================================================================================
echo.

echo 🔍 Checking system requirements...

REM Check Python
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ Python not found
    pause
    exit /b 1
)
echo ✅ Python found

REM Check Node.js
node --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ Node.js not found. Please install Node.js 18+
    pause
    exit /b 1
)
echo ✅ Node.js found

REM Check SUMO
sumo --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ SUMO not found. Please install SUMO and add to PATH
    pause
    exit /b 1
)
echo ✅ SUMO found

echo.
echo 📦 Installing dependencies...

REM Install Python dependencies
echo Installing Python backend dependencies...
python -m pip install -r backend/requirements.txt
if %errorlevel% neq 0 (
    echo ❌ Failed to install backend dependencies
    pause
    exit /b 1
)
echo ✅ Backend dependencies installed

REM Install Node.js dependencies
echo Installing Node.js frontend dependencies...
npm install
if %errorlevel% neq 0 (
    echo ❌ Failed to install frontend dependencies
    pause
    exit /b 1
)
echo ✅ Frontend dependencies installed

echo.
echo 🚀 Starting complete system...

REM Start backend in background
echo Starting SUMO WebSocket backend...
start "SUMO Backend" cmd /c "python backend/sumo_websocket_server.py & pause"

REM Wait a moment for backend to start
timeout /t 3 /nobreak >nul

REM Start frontend
echo Starting Next.js frontend...
start "Next.js Frontend" cmd /c "npm run dev & pause"

echo.
echo 🎉 System launched successfully!
echo 🌐 Frontend: http://localhost:3000
echo 🔌 WebSocket: ws://localhost:8765
echo 📱 Press any key to stop the system
echo ================================================================================
echo.

pause
