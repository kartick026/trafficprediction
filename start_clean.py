#!/usr/bin/env python3
"""
Clean AI Traffic Management System Launcher
Optimized for production use
"""

import subprocess
import sys
import time
import webbrowser
import os
from pathlib import Path

def print_banner():
    print("=" * 70)
    print("🚦 AI TRAFFIC MANAGEMENT SYSTEM - CLEAN LAUNCHER".center(70))
    print("=" * 70)
    print("🐍 Python Backend + ⚛️ Next.js Frontend".center(70))
    print("=" * 70)
    print()

def check_dependencies():
    """Check if all required dependencies are available"""
    print("🔍 Checking dependencies...")
    
    # Check Python
    try:
        result = subprocess.run([sys.executable, "--version"], capture_output=True, text=True)
        if result.returncode == 0:
            print(f"✅ Python {result.stdout.strip()}")
        else:
            print("❌ Python not found")
            return False
    except:
        print("❌ Python not found")
        return False
    
    # Check Node.js
    try:
        result = subprocess.run(["node", "--version"], capture_output=True, text=True)
        if result.returncode == 0:
            print(f"✅ Node.js {result.stdout.strip()}")
        else:
            print("❌ Node.js not found")
            return False
    except:
        print("❌ Node.js not found")
        return False
    
    # Check npm/npx
    try:
        result = subprocess.run(["npx", "--version"], capture_output=True, text=True)
        if result.returncode == 0:
            print(f"✅ npx {result.stdout.strip()}")
        else:
            print("❌ npx not found")
            return False
    except:
        print("❌ npx not found")
        return False
    
    return True

def install_dependencies():
    """Install required dependencies"""
    print("📦 Installing dependencies...")
    
    # Install Python dependencies
    try:
        subprocess.run([sys.executable, "-m", "pip", "install", "websockets"], 
                      check=True, capture_output=True)
        print("✅ Python dependencies installed")
    except subprocess.CalledProcessError:
        print("❌ Failed to install Python dependencies")
        return False
    
    # Install Node.js dependencies
    if not Path("node_modules").exists():
        try:
            subprocess.run(["npx", "npm", "install"], check=True, timeout=300)
            print("✅ Node.js dependencies installed")
        except (subprocess.CalledProcessError, subprocess.TimeoutExpired):
            print("❌ Failed to install Node.js dependencies")
            return False
    else:
        print("✅ Node.js dependencies already installed")
    
    return True

def start_services():
    """Start both frontend and backend services"""
    print("🚀 Starting services...")
    
    # Start frontend
    print("⚛️ Starting Next.js frontend...")
    frontend_process = subprocess.Popen(["npx", "next", "dev"], 
                                       stdout=subprocess.PIPE, 
                                       stderr=subprocess.PIPE, 
                                       text=True)
    
    # Start backend
    print("🐍 Starting Python backend...")
    backend_process = subprocess.Popen([sys.executable, "backend/sumo_websocket_server.py"], 
                                      stdout=subprocess.PIPE, 
                                      stderr=subprocess.PIPE, 
                                      text=True)
    
    return frontend_process, backend_process

def wait_for_frontend():
    """Wait for frontend to start and find the port"""
    print("⏳ Waiting for frontend to start...")
    
    # Try different ports
    for port in [3000, 3001, 3002, 3003, 3004]:
        try:
            import requests
            response = requests.get(f"http://localhost:{port}", timeout=2)
            if response.status_code == 200:
                print(f"✅ Frontend ready on http://localhost:{port}")
                return port
        except:
            continue
    
    print("⚠️  Frontend may still be starting...")
    return 3000  # Default port

def main():
    """Main launcher function"""
    print_banner()
    
    # Check dependencies
    if not check_dependencies():
        print("❌ Dependency check failed")
        return False
    
    # Install dependencies
    if not install_dependencies():
        print("❌ Dependency installation failed")
        return False
    
    # Start services
    frontend_process, backend_process = start_services()
    
    # Wait for frontend
    port = wait_for_frontend()
    
    # Open browser
    print(f"🌐 Opening browser to http://localhost:{port}")
    try:
        webbrowser.open(f"http://localhost:{port}")
        print("✅ Browser opened")
    except:
        print("⚠️  Could not open browser automatically")
    
    print("\n🎉 System launched successfully!")
    print(f"🌐 Frontend: http://localhost:{port}")
    print("🔌 Backend: ws://localhost:8765")
    print("\n📋 What to do next:")
    print("1. 🌐 Open the web interface")
    print("2. 🎮 Navigate to '3D Traffic View'")
    print("3. 🚦 Click 'Start Simulation'")
    print("4. 👀 Watch real-time 3D traffic!")
    
    print("\nPress Ctrl+C to stop all services")
    
    try:
        # Keep processes running
        while True:
            time.sleep(1)
            
            # Check if processes are still running
            if frontend_process.poll() is not None:
                print("❌ Frontend process stopped")
                break
            
            if backend_process.poll() is not None:
                print("❌ Backend process stopped")
                break
                
    except KeyboardInterrupt:
        print("\n👋 Shutting down services...")
        
        # Terminate processes
        frontend_process.terminate()
        backend_process.terminate()
        
        print("✅ Services stopped")
        print("👋 System shutdown complete")
    
    return True

if __name__ == "__main__":
    try:
        success = main()
        sys.exit(0 if success else 1)
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}")
        sys.exit(1)
