#!/usr/bin/env python3
"""
Test if services are running
"""

import subprocess
import time
import requests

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
        response = requests.get(url, timeout=3)
        return response.status_code == 200
    except:
        return False

def main():
    print("🔍 Checking AI Traffic Management System Status")
    print("=" * 50)
    
    # Check frontend
    print("🌐 Frontend (Next.js):")
    frontend_ports = [3000, 3001, 3002, 3003]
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
    
    # Check backend
    print("\n🐍 Backend (WebSocket):")
    if check_port(8765):
        print("   ✅ Port 8765 is open")
    else:
        print("   ❌ Port 8765 is closed")
        print("   ❌ Backend not running")
    
    # Summary
    print("\n📋 Summary:")
    if frontend_running:
        print("✅ Frontend is running")
        print("🌐 Open your browser to the URL shown above")
    else:
        print("❌ Frontend is not running")
        print("   Try: npm run dev")
    
    if check_port(8765):
        print("✅ Backend is running")
    else:
        print("❌ Backend is not running")
        print("   Try: python backend/sumo_websocket_server.py")
    
    print("\n🎯 Next steps:")
    print("1. If services are running, open your browser")
    print("2. Navigate to '3D Traffic View'")
    print("3. Click 'Start Simulation'")
    print("4. Watch real-time 3D traffic!")

if __name__ == "__main__":
    main()
