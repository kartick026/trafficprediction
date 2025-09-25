#!/usr/bin/env python3
"""
Check System Status
"""

import subprocess
import requests
import json
import time

def check_port(port):
    """Check if a port is open"""
    try:
        result = subprocess.run(['netstat', '-an'], capture_output=True, text=True)
        return f":{port}" in result.stdout
    except:
        return False

def check_http_service(url):
    """Check if HTTP service is responding"""
    try:
        response = requests.get(url, timeout=5)
        return response.status_code == 200
    except:
        return False

def check_websocket_service():
    """Check if WebSocket service is responding"""
    try:
        import websockets
        import asyncio
        
        async def test_ws():
            try:
                async with websockets.connect("ws://localhost:8765", timeout=5) as ws:
                    return True
            except:
                return False
        
        return asyncio.run(test_ws())
    except:
        return False

def main():
    print("🔍 Checking AI Traffic Management System Status")
    print("=" * 50)
    
    # Check frontend (Next.js)
    print("🌐 Frontend (Next.js):")
    frontend_ports = [3000, 3001, 3002]
    frontend_running = False
    
    for port in frontend_ports:
        if check_port(port):
            print(f"   ✅ Port {port} is open")
            if check_http_service(f"http://localhost:{port}"):
                print(f"   ✅ Frontend responding on http://localhost:{port}")
                frontend_running = True
                break
            else:
                print(f"   ⚠️  Port {port} open but service not responding")
        else:
            print(f"   ❌ Port {port} is closed")
    
    if not frontend_running:
        print("   ❌ Frontend not running")
    
    # Check backend (WebSocket)
    print("\n🐍 Backend (WebSocket):")
    if check_port(8765):
        print("   ✅ Port 8765 is open")
        if check_websocket_service():
            print("   ✅ WebSocket service responding")
        else:
            print("   ⚠️  Port 8765 open but WebSocket not responding")
    else:
        print("   ❌ Port 8765 is closed")
        print("   ❌ Backend not running")
    
    # Check SUMO
    print("\n🚦 SUMO:")
    try:
        result = subprocess.run(['sumo', '--version'], capture_output=True, text=True, timeout=5)
        if result.returncode == 0:
            print(f"   ✅ SUMO available: {result.stdout.strip()}")
        else:
            print("   ❌ SUMO command failed")
    except FileNotFoundError:
        print("   ❌ SUMO not found in PATH")
    except Exception as e:
        print(f"   ❌ SUMO check failed: {e}")
    
    # Summary
    print("\n📋 Summary:")
    if frontend_running:
        print("✅ Frontend is running")
    else:
        print("❌ Frontend is not running")
        print("   Run: npm run dev")
    
    if check_port(8765):
        print("✅ Backend is running")
    else:
        print("❌ Backend is not running")
        print("   Run: python backend/sumo_websocket_server.py")
    
    print("\n🌐 Access your application:")
    for port in frontend_ports:
        if check_port(port):
            print(f"   http://localhost:{port}")
            break
    else:
        print("   Frontend not available")

if __name__ == "__main__":
    main()
