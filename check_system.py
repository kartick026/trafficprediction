#!/usr/bin/env python3
"""
Quick System Status Check
"""

import subprocess
import webbrowser
import time

def check_ports():
    """Check if required ports are open"""
    try:
        result = subprocess.run(['netstat', '-an'], capture_output=True, text=True)
        ports = result.stdout
        
        frontend_ports = [3000, 3001, 3002, 3003, 3004]
        backend_port = 8765
        
        frontend_running = False
        backend_running = False
        
        for port in frontend_ports:
            if f":{port}" in ports:
                frontend_running = True
                print(f"✅ Frontend running on port {port}")
                break
        
        if f":{backend_port}" in ports:
            backend_running = True
            print(f"✅ Backend running on port {backend_port}")
        else:
            print(f"❌ Backend not running on port {backend_port}")
        
        return frontend_running, backend_running
        
    except Exception as e:
        print(f"Error checking ports: {e}")
        return False, False

def main():
    print("🔍 Checking AI Traffic Management System...")
    print("=" * 50)
    
    frontend_ok, backend_ok = check_ports()
    
    if frontend_ok:
        print("\n🌐 Frontend is running!")
        print("Open your browser to:")
        print("   http://localhost:3000")
        print("   http://localhost:3001") 
        print("   http://localhost:3002")
        print("   http://localhost:3003")
        print("   http://localhost:3004")
        print("\n🎯 Try these URLs until one works!")
    else:
        print("\n❌ Frontend not running")
        print("Try: npm run dev")
    
    if backend_ok:
        print("\n🐍 Backend is running!")
        print("WebSocket server on port 8765")
    else:
        print("\n❌ Backend not running")
        print("Try: python backend/sumo_websocket_server.py")
    
    print("\n🎉 System Status:")
    if frontend_ok and backend_ok:
        print("✅ Both services running - System ready!")
        print("\n🌐 Open your browser and navigate to:")
        print("   1. Home page")
        print("   2. 3D Traffic View tab")
        print("   3. Click 'Start Simulation'")
        print("   4. Watch real-time 3D traffic!")
    else:
        print("⚠️  Some services not running")
        print("   Check the error messages above")

if __name__ == "__main__":
    main()
