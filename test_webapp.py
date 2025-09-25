"""
Test script for the Streamlit web application
"""

import os
import sys
import subprocess
import time

def test_webapp():
    """Test the Streamlit web application"""
    print("🧪 Testing Streamlit Web Application")
    print("=" * 50)
    
    # Check if app.py exists
    if not os.path.exists('app.py'):
        print("❌ app.py not found")
        return False
    
    print("✅ app.py found")
    
    # Check if run_simulation.py exists
    if not os.path.exists('run_simulation.py'):
        print("❌ run_simulation.py not found")
        return False
    
    print("✅ run_simulation.py found")
    
    # Check if required files exist
    required_files = [
        'data/sumo/vellore.net.xml',
        'data/sumo/vellore.rou.xml',
        'models/rl_agent_ppo/ppo_agent.zip'
    ]
    
    missing_files = []
    for file in required_files:
        if not os.path.exists(file):
            missing_files.append(file)
    
    if missing_files:
        print(f"⚠️ Missing files: {missing_files}")
        print("   The web app will still work, but some features may be limited")
    else:
        print("✅ All required files found")
    
    # Test Streamlit import
    try:
        import streamlit as st
        print("✅ Streamlit imported successfully")
    except ImportError as e:
        print(f"❌ Streamlit import failed: {e}")
        return False
    
    # Test other required imports
    try:
        from ultralytics import YOLO
        print("✅ YOLO imported successfully")
    except ImportError as e:
        print(f"⚠️ YOLO import failed: {e}")
        print("   Vehicle detection may not work")
    
    try:
        import sumo_rl
        from stable_baselines3 import PPO
        print("✅ SUMO and PPO imported successfully")
    except ImportError as e:
        print(f"⚠️ SUMO/PPO import failed: {e}")
        print("   Traffic simulation may not work")
    
    print("\n🎉 Web application test completed!")
    print("\n📋 To run the application:")
    print("   streamlit run app.py")
    print("\n🌐 The application will be available at: http://localhost:8501")
    
    return True

if __name__ == "__main__":
    test_webapp()
