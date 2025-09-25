"""
AI Traffic Management System - Auto-Setup Streamlit Application

This application automatically:
1. Creates and activates a virtual environment
2. Installs all required packages
3. Sets up the system
4. Launches the web interface
"""

import os
import sys
import subprocess
import platform
from pathlib import Path

def print_status(message, status="INFO"):
    """Print status message with emoji"""
    emoji = {"INFO": "ℹ️", "SUCCESS": "✅", "ERROR": "❌", "WARNING": "⚠️", "SETUP": "🔧"}
    print(f"{emoji.get(status, 'ℹ️')} {message}")

def check_python_version():
    """Check if Python version is compatible"""
    version = sys.version_info
    if version.major < 3 or (version.major == 3 and version.minor < 8):
        print_status("Python 3.8+ is required", "ERROR")
        return False
    print_status(f"Python {version.major}.{version.minor}.{version.micro} detected", "SUCCESS")
    return True

def create_virtual_environment():
    """Create virtual environment if it doesn't exist"""
    venv_path = Path("venv")
    
    if venv_path.exists():
        print_status("Virtual environment already exists", "SUCCESS")
        return True
    
    print_status("Creating virtual environment...", "SETUP")
    try:
        subprocess.run([sys.executable, "-m", "venv", "venv"], check=True)
        print_status("Virtual environment created successfully", "SUCCESS")
        return True
    except subprocess.CalledProcessError as e:
        print_status(f"Failed to create virtual environment: {e}", "ERROR")
        return False

def get_pip_command():
    """Get the correct pip command for the platform"""
    if platform.system() == "Windows":
        return "venv\\Scripts\\pip"
    else:
        return "venv/bin/pip"

def install_requirements():
    """Install all required packages"""
    print_status("Installing required packages...", "SETUP")
    
    pip_cmd = get_pip_command()
    
    try:
        # Upgrade pip first
        subprocess.run([pip_cmd, "install", "--upgrade", "pip"], check=True)
        print_status("Pip upgraded successfully", "SUCCESS")
        
        # Install requirements
        subprocess.run([pip_cmd, "install", "-r", "requirements.txt"], check=True)
        print_status("All packages installed successfully", "SUCCESS")
        return True
        
    except subprocess.CalledProcessError as e:
        print_status(f"Failed to install packages: {e}", "ERROR")
        return False

def check_system_requirements():
    """Check if all required files exist"""
    print_status("Checking system requirements...", "SETUP")
    
    required_files = {
        "SUMO Network": "data/sumo/vellore.net.xml",
        "SUMO Routes": "data/sumo/vellore.rou.xml",
        "PPO Model": "models/rl_agent_ppo/ppo_agent.zip"
    }
    
    missing_files = []
    for name, path in required_files.items():
        if os.path.exists(path):
            print_status(f"✅ {name}", "SUCCESS")
        else:
            print_status(f"❌ {name} - {path}", "WARNING")
            missing_files.append(name)
    
    if missing_files:
        print_status(f"Missing files: {', '.join(missing_files)}", "WARNING")
        print_status("The web app will still work, but some features may be limited", "INFO")
    
    return len(missing_files) == 0

def launch_streamlit():
    """Launch the Streamlit application"""
    print_status("Launching Streamlit application...", "SETUP")
    
    if platform.system() == "Windows":
        streamlit_cmd = "venv\\Scripts\\streamlit"
    else:
        streamlit_cmd = "venv/bin/streamlit"
    
    try:
        print_status("🚀 Starting AI Traffic Management System Web Application", "SUCCESS")
        print_status("🌐 The application will be available at: http://localhost:8501", "INFO")
        print_status("📱 Press Ctrl+C to stop the application", "INFO")
        print("=" * 80)
        
        # Launch Streamlit
        subprocess.run([streamlit_cmd, "run", "app_streamlit.py"])
        
    except KeyboardInterrupt:
        print_status("Application stopped by user", "INFO")
    except subprocess.CalledProcessError as e:
        print_status(f"Failed to launch Streamlit: {e}", "ERROR")

def main():
    """Main setup and launch function"""
    print("🚦 AI Traffic Management System - Auto Setup")
    print("=" * 60)
    print("🤖 This application will automatically set up and launch the web interface")
    print()
    
    # Step 1: Check Python version
    if not check_python_version():
        return
    
    # Step 2: Create virtual environment
    if not create_virtual_environment():
        return
    
    # Step 3: Install requirements
    if not install_requirements():
        print_status("Some packages failed to install, but continuing...", "WARNING")
    
    # Step 4: Check system requirements
    check_system_requirements()
    
    # Step 5: Launch Streamlit
    print_status("Setup completed! Launching web application...", "SUCCESS")
    launch_streamlit()

if __name__ == "__main__":
    main()