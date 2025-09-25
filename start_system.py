#!/usr/bin/env python3
"""
Start AI Traffic Management System
"""

import subprocess
import sys
import time
import webbrowser
import os
from pathlib import Path

def print_banner():
    print("=" * 70)
    print("🚦 AI TRAFFIC MANAGEMENT SYSTEM".center(70))
    print("=" * 70)
    print("🐍 Starting Python Backend + ⚛️ Next.js Frontend".center(70))
    print("=" * 70)
    print()

def start_backend():
    """Start the Python backend"""
    print("🐍 Starting Python Backend...")
    try:
        # Check if backend directory exists
        if not Path("backend").exists():
            print("❌ Backend directory not found")
            return None
        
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
        # Check if package.json exists
        if not Path("package.json").exists():
            print("❌ package.json not found")
            return None
        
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
    """Wait for services to start"""
    print("⏳ Waiting for services to start...")
    
    # Wait for frontend
    for i in range(30):  # Wait up to 30 seconds
        try:
            import requests
            # Try different ports
            for port in [3000, 3001, 3002]:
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

def main():
    """Main function"""
    print_banner()
    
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
    
    print("\n🎉 System started successfully!")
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
    
    try:
        # Keep processes running
        while True:
            time.sleep(1)
            
            # Check if processes are still running
            if backend_process.poll() is not None:
                print("❌ Backend process stopped")
                break
            
            if frontend_process.poll() is not None:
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
    
    return True

if __name__ == "__main__":
    try:
        success = main()
        sys.exit(0 if success else 1)
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}")
        sys.exit(1)
