#!/usr/bin/env python3
"""
Script to push AI Traffic Management System to GitHub
"""

import subprocess
import sys
import os

def run_command(command):
    """Run a command and return the result"""
    try:
        result = subprocess.run(command, shell=True, capture_output=True, text=True)
        print(f"Command: {command}")
        print(f"Return code: {result.returncode}")
        if result.stdout:
            print(f"Output: {result.stdout}")
        if result.stderr:
            print(f"Error: {result.stderr}")
        return result.returncode == 0
    except Exception as e:
        print(f"Error running command: {e}")
        return False

def main():
    print("🚀 Pushing AI Traffic Management System to GitHub...")
    
    # Step 1: Initialize Git repository
    print("\n1. Initializing Git repository...")
    if not run_command("git init"):
        print("❌ Failed to initialize Git repository")
        return False
    
    # Step 2: Add all files
    print("\n2. Adding all files...")
    if not run_command("git add ."):
        print("❌ Failed to add files")
        return False
    
    # Step 3: Commit files
    print("\n3. Committing files...")
    if not run_command('git commit -m "AI Traffic Management System - Complete Implementation"'):
        print("❌ Failed to commit files")
        return False
    
    # Step 4: Set remote origin
    print("\n4. Setting remote origin...")
    if not run_command("git remote add origin https://github.com/kartick026/trafficprediction.git"):
        print("⚠️  Remote already exists, continuing...")
    
    # Step 5: Set main branch
    print("\n5. Setting main branch...")
    if not run_command("git branch -M main"):
        print("❌ Failed to set main branch")
        return False
    
    # Step 6: Push to GitHub
    print("\n6. Pushing to GitHub...")
    if not run_command("git push -u origin main --force"):
        print("❌ Failed to push to GitHub")
        return False
    
    print("\n✅ Successfully pushed to GitHub!")
    print("🌐 Repository: https://github.com/kartick026/trafficprediction.git")
    return True

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
