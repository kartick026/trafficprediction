@echo off
echo ================================================================================
echo 🎨 AI TRAFFIC MANAGEMENT SYSTEM - NEXT.JS FRONTEND
echo ================================================================================
echo 🚀 Beautiful, Modern, Responsive Web Application
echo 📱 Mobile-First Design with Smooth Animations
echo ⚡ Lightning Fast Performance with Next.js 14
echo ================================================================================
echo.

echo 🔍 Checking Node.js...
node --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ Error: Node.js is not installed.
    echo Please install Node.js 18+ from https://nodejs.org/
    pause
    exit /b 1
)

echo ✅ Node.js is installed
echo.

echo 🔍 Checking npm...
npm --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ Error: npm is not available.
    pause
    exit /b 1
)

echo ✅ npm is available
echo.

echo 📦 Installing dependencies...
npm install
if %errorlevel% neq 0 (
    echo ❌ Failed to install dependencies.
    pause
    exit /b 1
)

echo ✅ Dependencies installed successfully
echo.

echo 🎉 Setup completed! Launching Next.js application...
echo 🚀 Starting development server...
echo 🌐 The application will be available at: http://localhost:3000
echo 📱 Press Ctrl+C to stop the application
echo ================================================================================
echo.

npm run dev

pause
