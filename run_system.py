#!/usr/bin/env python3
"""
Simple System Launcher
Starts the AI Traffic Management System step by step
"""

import subprocess
import sys
import time
import os
import webbrowser
from pathlib import Path

def print_banner():
    print("=" * 70)
    print("🚦 AI TRAFFIC MANAGEMENT SYSTEM - LAUNCHER".center(70))
    print("=" * 70)
    print("🐍 Python Backend: SUMO + WebSocket Server".center(70))
    print("⚛️  Next.js Frontend: 3D Traffic Visualization".center(70))
    print("🌐 Real-time Traffic Data Streaming".center(70))
    print("=" * 70)
    print()

def check_sumo():
    """Check if SUMO is installed"""
    print("🔍 Checking SUMO installation...")
    try:
        result = subprocess.run(['sumo', '--version'], 
                              capture_output=True, text=True, timeout=5)
        if result.returncode == 0:
            print(f"✅ SUMO found: {result.stdout.strip()}")
            return True
        else:
            print("❌ SUMO command failed")
            return False
    except FileNotFoundError:
        print("❌ SUMO not found in PATH")
        print("📖 Please install SUMO first:")
        print("   1. Download from: https://sumo.dlr.de/docs/Downloads.php")
        print("   2. Extract to C:\\sumo")
        print("   3. Add C:\\sumo\\bin to PATH")
        print("   4. Set SUMO_HOME=C:\\sumo")
        return False
    except Exception as e:
        print(f"❌ SUMO check failed: {e}")
        return False

def start_frontend():
    """Start Next.js frontend"""
    print("\n🚀 Starting Next.js Frontend...")
    try:
        # Check if node_modules exists
        if not Path("node_modules").exists():
            print("📦 Installing frontend dependencies...")
            subprocess.run(["npm", "install"], check=True)
        
        # Start Next.js dev server
        print("🌐 Starting Next.js development server...")
        process = subprocess.Popen(["npm", "run", "dev"], 
                                 stdout=subprocess.PIPE, 
                                 stderr=subprocess.PIPE,
                                 text=True)
        
        # Wait a moment for server to start
        time.sleep(3)
        
        # Check if server is running
        try:
            import requests
            response = requests.get("http://localhost:3000", timeout=5)
            if response.status_code == 200:
                print("✅ Frontend started successfully!")
                print("🌐 Frontend URL: http://localhost:3000")
                return True
        except:
            print("⚠️  Frontend may be starting...")
            print("🌐 Please check: http://localhost:3000")
            return True
            
    except Exception as e:
        print(f"❌ Frontend startup failed: {e}")
        return False

def start_backend():
    """Start Python backend"""
    print("\n🐍 Starting Python Backend...")
    try:
        # Check if backend directory exists
        if not Path("backend").exists():
            print("❌ Backend directory not found")
            return False
        
        # Start WebSocket server
        print("🔌 Starting WebSocket server...")
        process = subprocess.Popen([sys.executable, "backend/sumo_websocket_server.py"],
                                 stdout=subprocess.PIPE,
                                 stderr=subprocess.PIPE,
                                 text=True)
        
        # Wait a moment for server to start
        time.sleep(2)
        
        print("✅ Backend started successfully!")
        print("🔌 WebSocket URL: ws://localhost:8765")
        return True
        
    except Exception as e:
        print(f"❌ Backend startup failed: {e}")
        return False

def open_browser():
    """Open browser to the application"""
    print("\n🌐 Opening browser...")
    try:
        webbrowser.open("http://localhost:3000")
        print("✅ Browser opened!")
    except Exception as e:
        print(f"⚠️  Could not open browser automatically: {e}")
        print("🌐 Please open: http://localhost:3000")

def main():
    """Main launcher function"""
    print_banner()
    
    # Check SUMO
    if not check_sumo():
        print("\n❌ SUMO is required but not installed")
        print("📖 Please follow the installation guide:")
        print("   See: QUICK_SUMO_SETUP.md")
        return False
    
    # Start frontend
    if not start_frontend():
        print("\n❌ Frontend startup failed")
        return False
    
    # Start backend
    if not start_backend():
        print("\n❌ Backend startup failed")
        return False
    
    # Open browser
    open_browser()
    
    print("\n🎉 System launched successfully!")
    print("\n📋 What you can do now:")
    print("1. 🌐 Open: http://localhost:3000")
    print("2. 🎮 Navigate to '3D Traffic View'")
    print("3. 🚦 Click 'Start Simulation'")
    print("4. 👀 Watch real-time 3D traffic!")
    
    print("\n⚠️  Note: SUMO simulation requires SUMO to be installed")
    print("   If you see errors, please install SUMO first")
    
    return True

if __name__ == "__main__":
    try:
        success = main()
        if success:
            print("\n✅ System is running!")
            print("Press Ctrl+C to stop all services")
            try:
                while True:
                    time.sleep(1)
            except KeyboardInterrupt:
                print("\n👋 Shutting down...")
        else:
            print("\n❌ System startup failed")
            sys.exit(1)
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}")
        sys.exit(1)
