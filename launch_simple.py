#!/usr/bin/env python3
"""
Simple AI Traffic Management System Launcher
Direct approach without complex checks
"""

import subprocess
import sys
import time
import webbrowser
import os
from pathlib import Path

def main():
    print("🚦 AI TRAFFIC MANAGEMENT SYSTEM - SIMPLE LAUNCHER")
    print("=" * 60)
    print()
    
    # Install Python dependencies
    print("📦 Installing Python dependencies...")
    try:
        subprocess.run([sys.executable, "-m", "pip", "install", "websockets"], 
                      check=True, capture_output=True)
        print("✅ Python dependencies ready")
    except:
        print("⚠️  Python dependencies may not be installed")
    
    # Install Node.js dependencies
    print("📦 Installing Node.js dependencies...")
    if not Path("node_modules").exists():
        try:
            subprocess.run(["npm", "install"], check=True, timeout=300)
            print("✅ Node.js dependencies installed")
        except:
            print("⚠️  Node.js dependencies may not be installed")
    else:
        print("✅ Node.js dependencies already installed")
    
    # Start backend
    print("🐍 Starting Python backend...")
    backend_process = subprocess.Popen([sys.executable, "backend/sumo_websocket_server.py"], 
                                      stdout=subprocess.PIPE, 
                                      stderr=subprocess.PIPE, 
                                      text=True)
    
    # Start frontend
    print("⚛️ Starting Next.js frontend...")
    frontend_process = subprocess.Popen(["npm", "run", "dev"], 
                                       stdout=subprocess.PIPE, 
                                       stderr=subprocess.PIPE, 
                                       text=True)
    
    # Wait a bit for services to start
    print("⏳ Waiting for services to start...")
    time.sleep(5)
    
    # Try to open browser
    print("🌐 Opening browser...")
    try:
        webbrowser.open("http://localhost:3000")
        print("✅ Browser opened")
    except:
        print("⚠️  Could not open browser automatically")
    
    print("\n🎉 System launched!")
    print("🌐 Frontend: http://localhost:3000 (or 3001, 3002, 3003, 3004)")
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

if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(f"\n❌ Error: {e}")
        sys.exit(1)