#!/usr/bin/env python3
"""
Complete AI Traffic Management System Launcher
Starts both frontend and backend with proper error handling
"""

import subprocess
import sys
import time
import webbrowser
import os
import threading
from pathlib import Path

def print_banner():
    print("=" * 80)
    print("🚦 AI TRAFFIC MANAGEMENT SYSTEM - COMPLETE LAUNCHER".center(80))
    print("=" * 80)
    print("🐍 Python Backend: SUMO + WebSocket Server".center(80))
    print("⚛️  Next.js Frontend: 3D Traffic Visualization".center(80))
    print("🌐 Real-time Traffic Data Streaming".center(80))
    print("=" * 80)
    print()

def check_dependencies():
    """Check if all required dependencies are available"""
    print("🔍 Checking system dependencies...")
    
    # Check Python packages
    try:
        import websockets
        print("✅ websockets module available")
    except ImportError:
        print("❌ websockets module not found")
        print("   Installing websockets...")
        subprocess.run([sys.executable, "-m", "pip", "install", "websockets"], check=True)
        print("✅ websockets installed")
    
    # Check Node.js
    try:
        result = subprocess.run(["node", "--version"], capture_output=True, text=True)
        if result.returncode == 0:
            print(f"✅ Node.js {result.stdout.strip()}")
        else:
            print("❌ Node.js not found")
            return False
    except FileNotFoundError:
        print("❌ Node.js not found")
        return False
    
    # Check npm
    try:
        result = subprocess.run(["npm", "--version"], capture_output=True, text=True)
        if result.returncode == 0:
            print(f"✅ npm {result.stdout.strip()}")
        else:
            print("❌ npm not found")
            return False
    except FileNotFoundError:
        print("❌ npm not found")
        return False
    
    return True

def install_frontend_dependencies():
    """Install frontend dependencies if needed"""
    print("📦 Checking frontend dependencies...")
    
    if not Path("node_modules").exists():
        print("📦 Installing frontend dependencies...")
        try:
            subprocess.run(["npm", "install"], check=True)
            print("✅ Frontend dependencies installed")
        except subprocess.CalledProcessError as e:
            print(f"❌ Failed to install frontend dependencies: {e}")
            return False
    else:
        print("✅ Frontend dependencies already installed")
    
    return True

def start_backend():
    """Start the Python backend server"""
    print("🐍 Starting Python Backend...")
    
    try:
        # Start backend process
        process = subprocess.Popen([
            sys.executable, "backend/sumo_websocket_server.py"
        ], stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
        
        print("✅ Backend process started")
        return process
    except Exception as e:
        print(f"❌ Failed to start backend: {e}")
        return None

def start_frontend():
    """Start the Next.js frontend"""
    print("⚛️ Starting Next.js Frontend...")
    
    try:
        # Start frontend process
        process = subprocess.Popen([
            "npm", "run", "dev"
        ], stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
        
        print("✅ Frontend process started")
        return process
    except Exception as e:
        print(f"❌ Failed to start frontend: {e}")
        return None

def wait_for_services():
    """Wait for services to start and find the correct port"""
    print("⏳ Waiting for services to start...")
    
    # Wait for frontend to start
    for i in range(30):  # Wait up to 30 seconds
        try:
            import requests
            # Try different ports
            for port in [3000, 3001, 3002, 3003]:
                try:
                    response = requests.get(f"http://localhost:{port}", timeout=2)
                    if response.status_code == 200:
                        print(f"✅ Frontend ready on http://localhost:{port}")
                        return port
                except:
                    continue
        except ImportError:
            print("⚠️  requests module not available, skipping HTTP check")
            break
        
        time.sleep(1)
        if i % 5 == 0:
            print(f"   Waiting... ({i+1}/30)")
    
    print("⚠️  Frontend may still be starting...")
    return 3002  # Default port

def open_browser(port):
    """Open browser to the application"""
    print(f"🌐 Opening browser to http://localhost:{port}")
    try:
        webbrowser.open(f"http://localhost:{port}")
        print("✅ Browser opened")
    except Exception as e:
        print(f"⚠️  Could not open browser: {e}")

def monitor_processes(backend_process, frontend_process):
    """Monitor processes and handle cleanup"""
    try:
        while True:
            time.sleep(1)
            
            # Check if processes are still running
            if backend_process and backend_process.poll() is not None:
                print("❌ Backend process stopped")
                break
            
            if frontend_process and frontend_process.poll() is not None:
                print("❌ Frontend process stopped")
                break
                
    except KeyboardInterrupt:
        print("\n👋 Shutting down services...")
        
        # Terminate processes
        if backend_process:
            backend_process.terminate()
            print("✅ Backend stopped")
        
        if frontend_process:
            frontend_process.terminate()
            print("✅ Frontend stopped")
        
        print("👋 System shutdown complete")

def main():
    """Main launcher function"""
    print_banner()
    
    # Check dependencies
    if not check_dependencies():
        print("❌ Dependency check failed")
        return False
    
    # Install frontend dependencies
    if not install_frontend_dependencies():
        print("❌ Frontend setup failed")
        return False
    
    # Start backend
    backend_process = start_backend()
    if not backend_process:
        print("❌ Cannot start system without backend")
        return False
    
    # Start frontend
    frontend_process = start_frontend()
    if not frontend_process:
        print("❌ Cannot start system without frontend")
        if backend_process:
            backend_process.terminate()
        return False
    
    # Wait for services
    port = wait_for_services()
    
    # Open browser
    open_browser(port)
    
    print("\n🎉 System launched successfully!")
    print(f"🌐 Frontend: http://localhost:{port}")
    print("🔌 Backend: ws://localhost:8765")
    print("\n📋 What to do next:")
    print("1. 🌐 Open the web interface")
    print("2. 🎮 Navigate to '3D Traffic View'")
    print("3. 🚦 Click 'Start Simulation'")
    print("4. 👀 Watch real-time 3D traffic!")
    
    print("\n⚠️  Note: SUMO simulation requires SUMO to be installed")
    print("   If you see errors, please install SUMO first")
    print("   See: QUICK_SUMO_SETUP.md")
    
    print("\nPress Ctrl+C to stop all services")
    
    # Monitor processes
    monitor_processes(backend_process, frontend_process)
    
    return True

if __name__ == "__main__":
    try:
        success = main()
        sys.exit(0 if success else 1)
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}")
        sys.exit(1)
