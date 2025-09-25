#!/usr/bin/env python3
"""
Optimized AI Traffic Management System Launcher
Clean, production-ready implementation
"""

import asyncio
import subprocess
import sys
import time
import webbrowser
import os
import signal
from pathlib import Path
from typing import Optional

class SystemLauncher:
    """Optimized system launcher with proper error handling"""
    
    def __init__(self):
        self.frontend_process: Optional[subprocess.Popen] = None
        self.backend_process: Optional[subprocess.Popen] = None
        self.running = True
        
    def print_banner(self):
        """Print system banner"""
        print("=" * 80)
        print("🚦 AI TRAFFIC MANAGEMENT SYSTEM - OPTIMIZED LAUNCHER".center(80))
        print("=" * 80)
        print("🐍 Python Backend: SUMO + WebSocket Server".center(80))
        print("⚛️  Next.js Frontend: 3D Traffic Visualization".center(80))
        print("🌐 Real-time Traffic Data Streaming".center(80))
        print("=" * 80)
        print()
    
    def check_dependencies(self) -> bool:
        """Check if all required dependencies are available"""
        print("🔍 Checking system dependencies...")
        
        # Check Python packages
        try:
            import websockets
            print("✅ websockets module available")
        except ImportError:
            print("❌ websockets module not found")
            print("   Installing websockets...")
            try:
                subprocess.run([sys.executable, "-m", "pip", "install", "websockets"], 
                             check=True, capture_output=True)
                print("✅ websockets installed")
            except subprocess.CalledProcessError:
                print("❌ Failed to install websockets")
                return False
        
        # Check Node.js
        try:
            result = subprocess.run(["node", "--version"], capture_output=True, text=True, timeout=5)
            if result.returncode == 0:
                print(f"✅ Node.js {result.stdout.strip()}")
            else:
                print("❌ Node.js not found")
                return False
        except (subprocess.CalledProcessError, FileNotFoundError, subprocess.TimeoutExpired):
            print("❌ Node.js not found")
            return False
        
        # Check npm
        try:
            result = subprocess.run(["npm", "--version"], capture_output=True, text=True, timeout=5)
            if result.returncode == 0:
                print(f"✅ npm {result.stdout.strip()}")
            else:
                print("❌ npm not found")
                return False
        except (subprocess.CalledProcessError, FileNotFoundError, subprocess.TimeoutExpired):
            print("❌ npm not found")
            return False
        
        return True
    
    def install_frontend_dependencies(self) -> bool:
        """Install frontend dependencies if needed"""
        print("📦 Checking frontend dependencies...")
        
        if not Path("node_modules").exists():
            print("📦 Installing frontend dependencies...")
            try:
                subprocess.run(["npm", "install"], check=True, timeout=300)
                print("✅ Frontend dependencies installed")
            except (subprocess.CalledProcessError, subprocess.TimeoutExpired) as e:
                print(f"❌ Frontend dependency installation failed: {e}")
                return False
        else:
            print("✅ Frontend dependencies already installed")
        
        return True
    
    def start_backend(self) -> bool:
        """Start the Python backend server"""
        print("🐍 Starting Python Backend...")
        try:
            self.backend_process = subprocess.Popen([
                sys.executable, "backend/sumo_websocket_server.py"
            ], stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
            
            print("✅ Backend process started")
            return True
        except Exception as e:
            print(f"❌ Failed to start backend: {e}")
            return False
    
    def start_frontend(self) -> bool:
        """Start the Next.js frontend"""
        print("⚛️ Starting Next.js Frontend...")
        try:
            self.frontend_process = subprocess.Popen([
                "npm", "run", "dev"
            ], stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
            
            print("✅ Frontend process started")
            return True
        except Exception as e:
            print(f"❌ Failed to start frontend: {e}")
            return False
    
    async def wait_for_services(self) -> Optional[int]:
        """Wait for services to start and find the correct port"""
        print("⏳ Waiting for services to start...")
        
        # Wait for frontend
        for i in range(30):  # Wait up to 30 seconds
            try:
                import requests
                # Try different ports
                for port in [3000, 3001, 3002, 3003, 3004]:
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
        return 3000  # Default port
    
    def open_browser(self, port: int):
        """Open browser to the application"""
        print(f"🌐 Opening browser to http://localhost:{port}")
        try:
            webbrowser.open(f"http://localhost:{port}")
            print("✅ Browser opened")
        except Exception as e:
            print(f"⚠️  Could not open browser: {e}")
    
    def cleanup(self):
        """Clean up processes"""
        print("\n👋 Shutting down services...")
        
        if self.frontend_process:
            self.frontend_process.terminate()
            print("✅ Frontend stopped")
        
        if self.backend_process:
            self.backend_process.terminate()
            print("✅ Backend stopped")
        
        print("👋 System shutdown complete")
    
    def signal_handler(self, signum, frame):
        """Handle shutdown signals"""
        print("\n🛑 Shutdown signal received...")
        self.running = False
        self.cleanup()
        sys.exit(0)
    
    async def main(self):
        """Main launcher function"""
        self.print_banner()
        
        # Set up signal handlers
        signal.signal(signal.SIGINT, self.signal_handler)
        signal.signal(signal.SIGTERM, self.signal_handler)
        
        # Check dependencies
        if not self.check_dependencies():
            print("❌ Dependency check failed")
            return False
        
        # Install frontend dependencies
        if not self.install_frontend_dependencies():
            print("❌ Frontend setup failed")
            return False
        
        # Start backend
        if not self.start_backend():
            print("❌ Cannot start system without backend")
            return False
        
        # Start frontend
        if not self.start_frontend():
            print("❌ Cannot start system without frontend")
            self.cleanup()
            return False
        
        # Wait for services
        port = await self.wait_for_services()
        
        # Open browser
        if port:
            self.open_browser(port)
        
        print("\n🎉 System launched successfully!")
        print(f"🌐 Frontend: http://localhost:{port or 3000}")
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
        
        # Keep processes running
        try:
            while self.running:
                time.sleep(1)
                
                # Check if processes are still running
                if self.backend_process and self.backend_process.poll() is not None:
                    print("❌ Backend process stopped")
                    break
                
                if self.frontend_process and self.frontend_process.poll() is not None:
                    print("❌ Frontend process stopped")
                    break
        except KeyboardInterrupt:
            pass
        finally:
            self.cleanup()
        
        return True

async def main():
    """Main entry point"""
    launcher = SystemLauncher()
    try:
        success = await launcher.main()
        sys.exit(0 if success else 1)
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}")
        launcher.cleanup()
        sys.exit(1)

if __name__ == "__main__":
    asyncio.run(main())
