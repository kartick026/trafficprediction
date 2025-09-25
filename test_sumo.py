#!/usr/bin/env python3
"""
Test SUMO Installation
"""

import subprocess
import sys
import os

def test_sumo():
    """Test if SUMO is properly installed"""
    print("🚦 Testing SUMO Installation")
    print("=" * 40)
    
    # Test 1: Check if sumo command exists
    print("🔍 Testing sumo command...")
    try:
        result = subprocess.run(['sumo', '--version'], 
                              capture_output=True, text=True, timeout=10)
        if result.returncode == 0:
            print(f"✅ SUMO command works: {result.stdout.strip()}")
            sumo_working = True
        else:
            print("❌ SUMO command failed")
            sumo_working = False
    except FileNotFoundError:
        print("❌ SUMO not found in PATH")
        sumo_working = False
    except Exception as e:
        print(f"❌ SUMO test failed: {e}")
        sumo_working = False
    
    # Test 2: Check SUMO_HOME
    print("\n🏠 Testing SUMO_HOME...")
    sumo_home = os.environ.get('SUMO_HOME')
    if sumo_home:
        print(f"✅ SUMO_HOME set to: {sumo_home}")
        if os.path.exists(sumo_home):
            print("✅ SUMO_HOME directory exists")
        else:
            print("❌ SUMO_HOME directory not found")
    else:
        print("❌ SUMO_HOME not set")
    
    # Test 3: Check PATH
    print("\n🛤️  Testing PATH...")
    path = os.environ.get('PATH', '')
    if 'sumo' in path.lower() or '\\sumo\\bin' in path:
        print("✅ SUMO found in PATH")
    else:
        print("❌ SUMO not found in PATH")
        print("   Please add C:\\sumo\\bin to your PATH")
    
    # Test 4: Try to run a simple SUMO simulation
    print("\n🧪 Testing SUMO simulation...")
    if sumo_working:
        try:
            # Create a minimal test configuration
            test_config = '''<?xml version="1.0" encoding="UTF-8"?>
<configuration xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xsi:noNamespaceSchemaLocation="http://sumo.dlr.de/xsd/sumoConfiguration.xsd">
    <input>
        <net-file value="data/sumo/simple.net.xml"/>
        <route-files value="data/sumo/simple.rou.xml"/>
    </input>
    <time>
        <begin value="0"/>
        <end value="10"/>
    </time>
</configuration>'''
            
            with open('test.sumocfg', 'w') as f:
                f.write(test_config)
            
            # Try to run SUMO
            result = subprocess.run(['sumo', '-c', 'test.sumocfg'], 
                                  capture_output=True, text=True, timeout=15)
            
            if result.returncode == 0:
                print("✅ SUMO simulation test passed")
            else:
                print(f"⚠️  SUMO simulation test failed: {result.stderr}")
            
            # Clean up
            try:
                os.remove('test.sumocfg')
            except:
                pass
                
        except Exception as e:
            print(f"⚠️  SUMO simulation test failed: {e}")
    
    # Summary
    print("\n📋 Installation Summary:")
    if sumo_working:
        print("✅ SUMO is properly installed and working!")
        print("\n🚀 You can now run:")
        print("   python launch_complete_system.py")
    else:
        print("❌ SUMO installation needs attention")
        print("\n📖 Please follow the installation guide:")
        print("   See: SUMO_INSTALLATION_GUIDE.md")
        print("\n🔧 Quick fix:")
        print("1. Download SUMO from: https://sumo.dlr.de/docs/Downloads.php")
        print("2. Extract to C:\\sumo")
        print("3. Add C:\\sumo\\bin to PATH")
        print("4. Set SUMO_HOME=C:\\sumo")
        print("5. Restart your terminal")

if __name__ == "__main__":
    test_sumo()
