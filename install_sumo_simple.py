#!/usr/bin/env python3
"""
Simple SUMO Installation for Windows
"""

import os
import subprocess
import sys

def install_sumo_simple():
    """Simple SUMO installation using pip"""
    print("🚦 Installing SUMO for Windows...")
    print("=" * 50)
    
    try:
        # Try to install sumo via pip (if available)
        print("📦 Attempting to install SUMO via pip...")
        result = subprocess.run([
            sys.executable, "-m", "pip", "install", "sumo"
        ], capture_output=True, text=True)
        
        if result.returncode == 0:
            print("✅ SUMO installed via pip")
            return True
        else:
            print("❌ SUMO not available via pip")
            print("📥 Please download SUMO manually from:")
            print("   https://sumo.dlr.de/docs/Downloads.php")
            print("\n🔧 Manual installation steps:")
            print("1. Download sumo-win64-1.15.0.zip")
            print("2. Extract to C:\\sumo")
            print("3. Add C:\\sumo\\bin to your PATH")
            print("4. Set SUMO_HOME=C:\\sumo")
            return False
            
    except Exception as e:
        print(f"❌ Installation failed: {e}")
        return False

def create_manual_installer():
    """Create a manual installation script"""
    print("\n📝 Creating manual installation script...")
    
    script_content = '''@echo off
echo ================================================================================
echo 🚦 SUMO MANUAL INSTALLATION SCRIPT
echo ================================================================================
echo.
echo 📥 Please follow these steps:
echo.
echo 1. Download SUMO from: https://sumo.dlr.de/docs/Downloads.php
echo 2. Download: sumo-win64-1.15.0.zip
echo 3. Extract to: C:\\sumo
echo 4. Add to PATH: C:\\sumo\\bin
echo 5. Set SUMO_HOME: C:\\sumo
echo.
echo 🔧 Automatic PATH setup (requires admin):
setx PATH "%PATH%;C:\\sumo\\bin" /M
setx SUMO_HOME "C:\\sumo" /M
echo.
echo ✅ Installation complete!
echo 🧪 Test with: sumo --version
echo.
pause
'''
    
    with open("install_sumo_manual.bat", "w") as f:
        f.write(script_content)
    
    print("✅ Created install_sumo_manual.bat")
    print("   Run this script as administrator for automatic setup")

def main():
    """Main function"""
    print("🚦 SUMO Installation Helper")
    print("=" * 40)
    
    # Try simple installation
    if install_sumo_simple():
        print("\n🎉 SUMO installed successfully!")
    else:
        print("\n📋 Manual installation required")
        create_manual_installer()
        print("\n🔧 Please run install_sumo_manual.bat as administrator")

if __name__ == "__main__":
    main()
