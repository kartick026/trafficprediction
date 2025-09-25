"""
AI Traffic Management System - Universal Launcher

This script will:
1. Check Python version
2. Create virtual environment if needed
3. Install all dependencies
4. Launch the web application
"""

import os
import sys
import subprocess
import platform
from pathlib import Path

def print_banner():
    """Print application banner"""
    print("=" * 80)
    print("🚦 AI TRAFFIC MANAGEMENT SYSTEM")
    print("=" * 80)
    print("🤖 Advanced AI Technologies for Smart Traffic Control")
    print("🌐 Web Application with Real-time Vehicle Detection")
    print("🎮 AI-Controlled Traffic Simulation")
    print("=" * 80)
    print()

def check_python():
    """Check Python version"""
    print("🔍 Checking Python version...")
    version = sys.version_info
    if version.major < 3 or (version.major == 3 and version.minor < 8):
        print(f"❌ Python {version.major}.{version.minor} detected")
        print("   Python 3.8+ is required")
        return False
    print(f"✅ Python {version.major}.{version.minor}.{version.micro} - OK")
    return True

def setup_venv():
    """Setup virtual environment"""
    print("🔧 Setting up virtual environment...")
    
    venv_path = Path("venv")
    if venv_path.exists():
        print("✅ Virtual environment already exists")
        return True
    
    try:
        subprocess.run([sys.executable, "-m", "venv", "venv"], check=True)
        print("✅ Virtual environment created")
        return True
    except subprocess.CalledProcessError:
        print("❌ Failed to create virtual environment")
        return False

def install_packages():
    """Install required packages"""
    print("📦 Installing packages...")
    
    # Get pip command
    if platform.system() == "Windows":
        pip_cmd = "venv\\Scripts\\pip"
    else:
        pip_cmd = "venv/bin/pip"
    
    try:
        # Upgrade pip
        subprocess.run([pip_cmd, "install", "--upgrade", "pip"], check=True)
        print("✅ Pip upgraded")
        
        # Install essential packages first
        essential = [
            "streamlit==1.50.0",
            "numpy==1.26.4",
            "pandas==2.2.2",
            "ultralytics==8.2.28",
            "opencv-python==4.8.1.78"
        ]
        
        for package in essential:
            print(f"   Installing {package}...")
            subprocess.run([pip_cmd, "install", package], check=True)
        
        print("✅ Essential packages installed")
        
        # Try to install remaining packages
        try:
            subprocess.run([pip_cmd, "install", "-r", "requirements.txt"], check=True)
            print("✅ All packages installed")
        except subprocess.CalledProcessError:
            print("⚠️ Some packages failed to install, but essential ones are ready")
        
        return True
        
    except subprocess.CalledProcessError as e:
        print(f"❌ Package installation failed: {e}")
        return False

def check_files():
    """Check if required files exist"""
    print("📁 Checking required files...")
    
    files = [
        ("SUMO Network", "data/sumo/vellore.net.xml"),
        ("SUMO Routes", "data/sumo/vellore.rou.xml"),
        ("PPO Model", "models/rl_agent_ppo/ppo_agent.zip")
    ]
    
    all_good = True
    for name, path in files:
        if os.path.exists(path):
            print(f"✅ {name}")
        else:
            print(f"❌ {name} - {path}")
            all_good = False
    
    if not all_good:
        print("⚠️ Some files are missing, but the app will still work")
    
    return True

def launch_app():
    """Launch the Streamlit application"""
    print("🚀 Launching web application...")
    
    # Get streamlit command
    if platform.system() == "Windows":
        streamlit_cmd = "venv\\Scripts\\streamlit"
    else:
        streamlit_cmd = "venv/bin/streamlit"
    
    print("🌐 The application will be available at: http://localhost:8501")
    print("📱 Press Ctrl+C to stop the application")
    print("=" * 80)
    
    try:
        subprocess.run([streamlit_cmd, "run", "app_streamlit.py"])
    except KeyboardInterrupt:
        print("\n👋 Application stopped by user")
    except Exception as e:
        print(f"❌ Failed to launch: {e}")
        print("💡 Try running manually: streamlit run app_streamlit.py")

def main():
    """Main launcher function"""
    print_banner()
    
    # Check Python
    if not check_python():
        input("Press Enter to exit...")
        return
    
    # Setup virtual environment
    if not setup_venv():
        input("Press Enter to exit...")
        return
    
    # Install packages
    if not install_packages():
        print("⚠️ Some packages failed, but trying to continue...")
    
    # Check files
    check_files()
    
    # Launch application
    print("\n🎉 Setup completed! Launching application...")
    launch_app()

if __name__ == "__main__":
    main()
