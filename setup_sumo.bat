@echo off
echo ================================================================================
echo 🚦 SUMO QUICK SETUP FOR WINDOWS
echo ================================================================================
echo.
echo 📥 Please download SUMO manually:
echo    1. Go to: https://sumo.dlr.de/docs/Downloads.php
echo    2. Download: sumo-win64-1.15.0.zip
echo    3. Extract to: C:\sumo
echo.
echo 🔧 Setting up environment variables...
echo.

REM Add to PATH
setx PATH "%PATH%;C:\sumo\bin" /M
if %errorlevel% neq 0 (
    echo ⚠️  Failed to set system PATH, trying user PATH...
    setx PATH "%PATH%;C:\sumo\bin"
)

REM Set SUMO_HOME
setx SUMO_HOME "C:\sumo" /M
if %errorlevel% neq 0 (
    echo ⚠️  Failed to set system SUMO_HOME, trying user...
    setx SUMO_HOME "C:\sumo"
)

echo.
echo ✅ Environment variables set!
echo.
echo 🧪 Testing SUMO installation...
C:\sumo\bin\sumo.exe --version
if %errorlevel% neq 0 (
    echo ❌ SUMO test failed. Please check installation.
    pause
    exit /b 1
)

echo.
echo 🎉 SUMO setup completed!
echo.
echo 📋 Next steps:
echo    1. Restart your terminal
echo    2. Run: python test_sumo.py
echo    3. Run: python launch_complete_system.py
echo.
pause
