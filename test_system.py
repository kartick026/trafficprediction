#!/usr/bin/env python3
"""
Test script for the complete AI Traffic Management System
"""

import subprocess
import sys
import os
import time
import json
import websockets
import asyncio

def test_requirements():
    """Test if all requirements are met"""
    print("🔍 Testing system requirements...")
    
    # Test Python
    try:
        result = subprocess.run([sys.executable, "--version"], capture_output=True, text=True)
        print(f"✅ Python: {result.stdout.strip()}")
    except:
        print("❌ Python not found")
        return False
    
    # Test Node.js
    try:
        result = subprocess.run(["node", "--version"], capture_output=True, text=True)
        print(f"✅ Node.js: {result.stdout.strip()}")
    except:
        print("❌ Node.js not found")
        return False
    
    # Test SUMO
    try:
        result = subprocess.run(["sumo", "--version"], capture_output=True, text=True)
        print(f"✅ SUMO: {result.stdout.split()[1] if len(result.stdout.split()) > 1 else 'Found'}")
    except:
        print("❌ SUMO not found")
        return False
    
    # Test required files
    required_files = [
        "backend/sumo_websocket_server.py",
        "data/sumo/vellore.sumocfg",
        "package.json",
        "app/components/TrafficVisualization3D.tsx"
    ]
    
    for file in required_files:
        if os.path.exists(file):
            print(f"✅ Found: {file}")
        else:
            print(f"❌ Missing: {file}")
            return False
    
    return True

def test_backend_dependencies():
    """Test backend dependencies"""
    print("\n📦 Testing backend dependencies...")
    try:
        subprocess.run([
            sys.executable, "-m", "pip", "install", 
            "-r", "backend/requirements.txt"
        ], check=True, capture_output=True)
        print("✅ Backend dependencies installed")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Failed to install backend dependencies: {e}")
        return False

def test_frontend_dependencies():
    """Test frontend dependencies"""
    print("\n📦 Testing frontend dependencies...")
    try:
        subprocess.run(["npm", "install"], check=True, capture_output=True)
        print("✅ Frontend dependencies installed")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Failed to install frontend dependencies: {e}")
        return False

async def test_websocket_connection():
    """Test WebSocket connection"""
    print("\n🔌 Testing WebSocket connection...")
    try:
        async with websockets.connect("ws://localhost:8765") as websocket:
            print("✅ WebSocket connection successful")
            return True
    except Exception as e:
        print(f"❌ WebSocket connection failed: {e}")
        return False

def test_http_connection():
    """Test HTTP connection to frontend"""
    print("\n🌐 Testing HTTP connection...")
    try:
        import urllib.request
        response = urllib.request.urlopen("http://localhost:3000", timeout=5)
        if response.getcode() == 200:
            print("✅ HTTP connection successful")
            return True
        else:
            print(f"❌ HTTP connection failed: {response.getcode()}")
            return False
    except Exception as e:
        print(f"❌ HTTP connection failed: {e}")
        return False

def main():
    """Main test function"""
    print("=" * 60)
    print("🧪 AI TRAFFIC MANAGEMENT SYSTEM - SYSTEM TEST")
    print("=" * 60)
    
    # Test requirements
    if not test_requirements():
        print("\n❌ System requirements not met")
        return False
    
    # Test dependencies
    if not test_backend_dependencies():
        print("\n❌ Backend dependencies failed")
        return False
    
    if not test_frontend_dependencies():
        print("\n❌ Frontend dependencies failed")
        return False
    
    print("\n✅ All tests passed! System is ready to run.")
    print("\n🚀 To start the complete system, run:")
    print("   python launch_complete_system.py")
    print("\n🌐 Then open: http://localhost:3000")
    
    return True

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
