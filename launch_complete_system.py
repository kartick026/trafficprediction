#!/usr/bin/env python3
"""
Complete AI Traffic Management System Launcher
Starts both the Python backend (SUMO + WebSocket) and Next.js frontend
"""

import subprocess
import sys
import os
import time
import threading
import signal
import platform
from pathlib import Path

class SystemLauncher:
    def __init__(self):
        self.backend_process = None
        self.frontend_process = None
        self.running = True
        
    def print_banner(self):
        """Print system banner"""
        print("=" * 80)
        print("🚦 AI TRAFFIC MANAGEMENT SYSTEM - COMPLETE LAUNCHER".center(80))
        print("=" * 80)
        print("🐍 Python Backend: SUMO + WebSocket Server".center(80))
        print("⚛️  Next.js Frontend: 3D Traffic Visualization".center(80))
        print("🌐 Real-time Traffic Data Streaming".center(80))
        print("=" * 80)
        print()
    
    def check_requirements(self):
        """Check if all requirements are met"""
        print("🔍 Checking system requirements...")
        
        # Check Python
        try:
            result = subprocess.run([sys.executable, "--version"], capture_output=True, text=True)
            print(f"✅ Python: {result.stdout.strip()}")
        except:
            print("❌ Python not found")
            return False
        
        # Check Node.js
        try:
            result = subprocess.run(["node", "--version"], capture_output=True, text=True)
            print(f"✅ Node.js: {result.stdout.strip()}")
        except:
            print("❌ Node.js not found. Please install Node.js 18+")
            return False
        
        # Check SUMO
        try:
            result = subprocess.run(["sumo", "--version"], capture_output=True, text=True)
            print(f"✅ SUMO: {result.stdout.split()[1] if len(result.stdout.split()) > 1 else 'Found'}")
        except:
            print("❌ SUMO not found. Please install SUMO and add to PATH")
            return False
        
        # Check if files exist
        required_files = [
            "backend/sumo_websocket_server.py",
            "data/sumo/vellore.sumocfg",
            "data/sumo/vellore.net.xml",
            "data/sumo/vellore.rou.xml",
            "package.json"
        ]
        
        for file in required_files:
            if not os.path.exists(file):
                print(f"❌ Missing file: {file}")
                return False
            else:
                print(f"✅ Found: {file}")
        
        return True
    
    def install_backend_dependencies(self):
        """Install Python backend dependencies"""
        print("📦 Installing backend dependencies...")
        try:
            subprocess.run([
                sys.executable, "-m", "pip", "install", 
                "-r", "backend/requirements.txt"
            ], check=True)
            print("✅ Backend dependencies installed")
            return True
        except subprocess.CalledProcessError as e:
            print(f"❌ Failed to install backend dependencies: {e}")
            return False
    
    def install_frontend_dependencies(self):
        """Install Node.js frontend dependencies"""
        print("📦 Installing frontend dependencies...")
        try:
            subprocess.run(["npm", "install"], check=True)
            print("✅ Frontend dependencies installed")
            return True
        except subprocess.CalledProcessError as e:
            print(f"❌ Failed to install frontend dependencies: {e}")
            return False
    
    def start_backend(self):
        """Start the Python backend server"""
        print("🚀 Starting SUMO WebSocket backend...")
        try:
            self.backend_process = subprocess.Popen([
                sys.executable, "backend/sumo_websocket_server.py"
            ], stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
            
            # Give backend time to start
            time.sleep(3)
            
            if self.backend_process.poll() is None:
                print("✅ Backend server started successfully")
                return True
            else:
                stdout, stderr = self.backend_process.communicate()
                print(f"❌ Backend failed to start: {stderr}")
                return False
        except Exception as e:
            print(f"❌ Error starting backend: {e}")
            return False
    
    def start_frontend(self):
        """Start the Next.js frontend"""
        print("🚀 Starting Next.js frontend...")
        try:
            self.frontend_process = subprocess.Popen([
                "npm", "run", "dev"
            ], stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
            
            # Give frontend time to start
            time.sleep(5)
            
            if self.frontend_process.poll() is None:
                print("✅ Frontend server started successfully")
                return True
            else:
                stdout, stderr = self.frontend_process.communicate()
                print(f"❌ Frontend failed to start: {stderr}")
                return False
        except Exception as e:
            print(f"❌ Error starting frontend: {e}")
            return False
    
    def monitor_processes(self):
        """Monitor running processes"""
        while self.running:
            if self.backend_process and self.backend_process.poll() is not None:
                print("⚠️  Backend process stopped unexpectedly")
                break
            
            if self.frontend_process and self.frontend_process.poll() is not None:
                print("⚠️  Frontend process stopped unexpectedly")
                break
            
            time.sleep(1)
    
    def cleanup(self):
        """Clean up processes"""
        print("\n🛑 Shutting down system...")
        self.running = False
        
        if self.backend_process:
            self.backend_process.terminate()
            try:
                self.backend_process.wait(timeout=5)
            except subprocess.TimeoutExpired:
                self.backend_process.kill()
            print("✅ Backend stopped")
        
        if self.frontend_process:
            self.frontend_process.terminate()
            try:
                self.frontend_process.wait(timeout=5)
            except subprocess.TimeoutExpired:
                self.frontend_process.kill()
            print("✅ Frontend stopped")
    
    def run(self):
        """Main launcher function"""
        self.print_banner()
        
        # Check requirements
        if not self.check_requirements():
            print("❌ System requirements not met. Please fix the issues above.")
            return False
        
        # Install dependencies
        if not self.install_backend_dependencies():
            return False
        
        if not self.install_frontend_dependencies():
            return False
        
        # Start backend
        if not self.start_backend():
            return False
        
        # Start frontend
        if not self.start_frontend():
            self.cleanup()
            return False
        
        print("\n🎉 System launched successfully!")
        print("🌐 Frontend: http://localhost:3000")
        print("🔌 WebSocket: ws://localhost:8765")
        print("📱 Press Ctrl+C to stop the system")
        print("=" * 80)
        
        # Set up signal handler for graceful shutdown
        def signal_handler(sig, frame):
            self.cleanup()
            sys.exit(0)
        
        signal.signal(signal.SIGINT, signal_handler)
        signal.signal(signal.SIGTERM, signal_handler)
        
        # Monitor processes
        try:
            self.monitor_processes()
        except KeyboardInterrupt:
            pass
        finally:
            self.cleanup()
        
        return True

def main():
    launcher = SystemLauncher()
    success = launcher.run()
    sys.exit(0 if success else 1)

if __name__ == "__main__":
    main()
