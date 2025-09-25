#!/usr/bin/env python3
"""
AI Traffic Management System - Next.js Frontend Launcher
Automatically sets up and launches the beautiful Next.js frontend
"""

import subprocess
import sys
import os
import platform
import time
import json
from pathlib import Path

def print_banner():
    """Prints a beautiful banner for the Next.js frontend"""
    print("=" * 80)
    print("🎨 AI TRAFFIC MANAGEMENT SYSTEM - NEXT.JS FRONTEND".center(80))
    print("=" * 80)
    print("🚀 Beautiful, Modern, Responsive Web Application".center(80))
    print("📱 Mobile-First Design with Smooth Animations".center(80))
    print("⚡ Lightning Fast Performance with Next.js 14".center(80))
    print("=" * 80)
    print()

def check_node_version():
    """Checks if Node.js is installed and has the correct version"""
    print("🔍 Checking Node.js version...")
    try:
        result = subprocess.run(['node', '--version'], capture_output=True, text=True, check=True)
        version = result.stdout.strip()
        print(f"✅ Node.js {version} - OK")
        
        # Check if version is 18 or higher
        major_version = int(version[1:].split('.')[0])
        if major_version < 18:
            print("❌ Error: Node.js 18 or higher is required.")
            print("Please install Node.js 18+ from https://nodejs.org/")
            return False
        return True
    except (subprocess.CalledProcessError, FileNotFoundError):
        print("❌ Error: Node.js is not installed.")
        print("Please install Node.js 18+ from https://nodejs.org/")
        return False

def check_npm():
    """Checks if npm is available"""
    print("🔍 Checking npm...")
    try:
        result = subprocess.run(['npm', '--version'], capture_output=True, text=True, check=True)
        version = result.stdout.strip()
        print(f"✅ npm {version} - OK")
        return True
    except (subprocess.CalledProcessError, FileNotFoundError):
        print("❌ Error: npm is not available.")
        return False

def install_dependencies():
    """Installs Node.js dependencies"""
    print("📦 Installing dependencies...")
    try:
        # Install dependencies
        subprocess.run(['npm', 'install'], check=True)
        print("✅ Dependencies installed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Failed to install dependencies: {e}")
        return False

def check_required_files():
    """Checks for required project files"""
    print("📁 Checking required files...")
    required_files = [
        'package.json',
        'next.config.js',
        'tailwind.config.js',
        'app/layout.tsx',
        'app/page.tsx'
    ]
    
    missing_files = []
    for file in required_files:
        if not os.path.exists(file):
            missing_files.append(file)
        else:
            print(f"✅ Found: {file}")
    
    if missing_files:
        print(f"❌ Missing files: {', '.join(missing_files)}")
        return False
    
    print("✅ All required files found")
    return True

def build_project():
    """Builds the Next.js project"""
    print("🔨 Building Next.js project...")
    try:
        subprocess.run(['npm', 'run', 'build'], check=True)
        print("✅ Project built successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Build failed: {e}")
        print("⚠️ Trying to continue with development mode...")
        return False

def launch_development_server():
    """Launches the Next.js development server"""
    print("\n🎉 Setup completed! Launching Next.js application...")
    print("🚀 Starting development server...")
    print("🌐 The application will be available at: http://localhost:3000")
    print("📱 Press Ctrl+C to stop the application")
    print("=" * 80)
    
    try:
        subprocess.run(['npm', 'run', 'dev'])
    except KeyboardInterrupt:
        print("\n👋 Application stopped by user")
    except Exception as e:
        print(f"❌ Failed to launch: {e}")
        print("💡 Try running manually: npm run dev")

def main():
    """Main launcher function"""
    print_banner()
    
    # Check prerequisites
    if not check_node_version():
        sys.exit(1)
    
    if not check_npm():
        sys.exit(1)
    
    # Check required files
    if not check_required_files():
        print("❌ Required files are missing. Please ensure you're in the correct directory.")
        sys.exit(1)
    
    # Install dependencies
    if not install_dependencies():
        print("❌ Failed to install dependencies. Please check your internet connection.")
        sys.exit(1)
    
    # Try to build (optional)
    build_project()
    
    # Launch development server
    launch_development_server()

if __name__ == "__main__":
    main()
