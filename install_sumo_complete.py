#!/usr/bin/env python3
"""
Complete SUMO Installation Script for Windows
Handles download, extraction, and configuration
"""

import os
import sys
import subprocess
import urllib.request
import zipfile
import shutil
from pathlib import Path

def print_banner():
    print("=" * 70)
    print("🚦 SUMO COMPLETE INSTALLATION FOR WINDOWS".center(70))
    print("=" * 70)
    print("📥 Downloading SUMO 1.15.0".center(70))
    print("📦 Extracting and configuring".center(70))
    print("🔧 Setting up environment variables".center(70))
    print("=" * 70)
    print()

def download_sumo():
    """Download SUMO from official source"""
    print("📥 Downloading SUMO...")
    
    # SUMO download URL
    url = "https://sumo.dlr.de/releases/1.15.0/sumo-win64-1.15.0.zip"
    filename = "sumo-win64-1.15.0.zip"
    
    try:
        print(f"   Downloading from: {url}")
        urllib.request.urlretrieve(url, filename)
        print(f"✅ Downloaded: {filename}")
        return filename
    except Exception as e:
        print(f"❌ Download failed: {e}")
        return None

def extract_sumo(zip_file):
    """Extract SUMO to C:\\sumo"""
    print("📦 Extracting SUMO...")
    
    try:
        # Create C:\\sumo directory
        sumo_dir = Path("C:/sumo")
        sumo_dir.mkdir(exist_ok=True)
        
        # Extract zip file
        with zipfile.ZipFile(zip_file, 'r') as zip_ref:
            zip_ref.extractall("C:/")
        
        print("✅ Extracted to C:\\sumo")
        
        # Clean up zip file
        os.remove(zip_file)
        print("🗑️  Cleaned up download file")
        
        return True
    except Exception as e:
        print(f"❌ Extraction failed: {e}")
        return False

def setup_environment():
    """Setup environment variables"""
    print("🔧 Setting up environment variables...")
    
    try:
        # Add to PATH
        bin_path = "C:\\sumo\\bin"
        current_path = os.environ.get('PATH', '')
        
        if bin_path not in current_path:
            new_path = f"{current_path};{bin_path}"
            os.environ['PATH'] = new_path
            
            # Try to set system PATH
            try:
                subprocess.run(['setx', 'PATH', new_path, '/M'], 
                             check=True, capture_output=True)
                print("✅ Added to system PATH")
            except:
                subprocess.run(['setx', 'PATH', new_path], 
                             check=True, capture_output=True)
                print("✅ Added to user PATH")
        else:
            print("✅ Already in PATH")
        
        # Set SUMO_HOME
        try:
            subprocess.run(['setx', 'SUMO_HOME', 'C:\\sumo', '/M'], 
                         check=True, capture_output=True)
            print("✅ Set SUMO_HOME system-wide")
        except:
            subprocess.run(['setx', 'SUMO_HOME', 'C:\\sumo'], 
                         check=True, capture_output=True)
            print("✅ Set SUMO_HOME for user")
        
        os.environ['SUMO_HOME'] = 'C:\\sumo'
        
        return True
    except Exception as e:
        print(f"❌ Environment setup failed: {e}")
        return False

def create_test_files():
    """Create test SUMO files"""
    print("📝 Creating test SUMO files...")
    
    try:
        # Create data/sumo directory
        sumo_data_dir = Path("data/sumo")
        sumo_data_dir.mkdir(parents=True, exist_ok=True)
        
        # Create simple network
        network_content = '''<?xml version="1.0" encoding="UTF-8"?>
<net version="1.9" junctionCornerDetail="5" limitTurnSpeed="5.5" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xsi:noNamespaceSchemaLocation="http://sumo.dlr.de/xsd/net_file.xsd">
    <location netOffset="0.00,0.00" convBoundary="0.00,0.00,100.00,100.00" origBoundary="-10000000000.00,-10000000000.00,10000000000.00,10000000000.00" projParameter="!"/>
    <edge id="edge1" from="junction1" to="junction2" priority="1">
        <lane id="edge1_0" index="0" speed="13.89" length="100.00" shape="0.00,0.00 100.00,0.00"/>
    </edge>
    <edge id="edge2" from="junction2" to="junction1" priority="1">
        <lane id="edge2_0" index="0" speed="13.89" length="100.00" shape="100.00,0.00 0.00,0.00"/>
    </edge>
    <junction id="junction1" type="priority" x="0.00" y="0.00" incLanes="edge2_0" intLanes="" shape="0.00,0.00 0.00,0.00"/>
    <junction id="junction2" type="priority" x="100.00" y="0.00" incLanes="edge1_0" intLanes="" shape="100.00,0.00 100.00,0.00"/>
</net>'''
        
        with open(sumo_data_dir / "simple.net.xml", "w") as f:
            f.write(network_content)
        
        # Create simple routes
        route_content = '''<?xml version="1.0" encoding="UTF-8"?>
<routes xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xsi:noNamespaceSchemaLocation="http://sumo.dlr.de/xsd/routes_file.xsd">
    <vType id="car" accel="2.5" decel="4.5" sigma="0.5" length="5" maxSpeed="50"/>
    <vType id="ambulance" accel="3.0" decel="6.0" sigma="0.3" length="6" maxSpeed="80"/>
    <route id="route1" edges="edge1 edge2"/>
    <vehicle id="veh0" type="car" route="route1" depart="0"/>
    <vehicle id="veh1" type="car" route="route1" depart="5"/>
    <vehicle id="amb1" type="ambulance" route="route1" depart="10"/>
</routes>'''
        
        with open(sumo_data_dir / "simple.rou.xml", "w") as f:
            f.write(route_content)
        
        # Create SUMO config
        config_content = '''<?xml version="1.0" encoding="UTF-8"?>
<configuration xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xsi:noNamespaceSchemaLocation="http://sumo.dlr.de/xsd/sumoConfiguration.xsd">
    <input>
        <net-file value="simple.net.xml"/>
        <route-files value="simple.rou.xml"/>
    </input>
    <time>
        <begin value="0"/>
        <end value="100"/>
        <step-length value="0.1"/>
    </time>
    <traci_server>
        <remote-port value="8813"/>
    </traci_server>
</configuration>'''
        
        with open(sumo_data_dir / "simple.sumocfg", "w") as f:
            f.write(config_content)
        
        print("✅ Created test SUMO files")
        return True
    except Exception as e:
        print(f"❌ Failed to create test files: {e}")
        return False

def test_installation():
    """Test SUMO installation"""
    print("🧪 Testing SUMO installation...")
    
    try:
        # Test sumo command
        result = subprocess.run(['sumo', '--version'], 
                              capture_output=True, text=True, timeout=10)
        if result.returncode == 0:
            print(f"✅ SUMO command works: {result.stdout.strip()}")
            return True
        else:
            print("❌ SUMO command failed")
            return False
    except Exception as e:
        print(f"❌ SUMO test failed: {e}")
        return False

def main():
    """Main installation function"""
    print_banner()
    
    # Check if already installed
    if test_installation():
        print("✅ SUMO is already installed!")
        return True
    
    # Download SUMO
    zip_file = download_sumo()
    if not zip_file:
        return False
    
    # Extract SUMO
    if not extract_sumo(zip_file):
        return False
    
    # Setup environment
    if not setup_environment():
        print("⚠️  Environment setup failed, but SUMO is installed")
        print("   Please manually add C:\\sumo\\bin to PATH")
        print("   And set SUMO_HOME=C:\\sumo")
    
    # Create test files
    create_test_files()
    
    # Test installation
    print("\n🔄 Testing installation...")
    print("   Please restart your terminal and run:")
    print("   python test_sumo.py")
    
    print("\n🎉 SUMO installation completed!")
    print("\n📋 Next steps:")
    print("1. Restart your terminal")
    print("2. Run: python test_sumo.py")
    print("3. Run: python launch_complete_system.py")
    
    return True

if __name__ == "__main__":
    try:
        success = main()
        sys.exit(0 if success else 1)
    except KeyboardInterrupt:
        print("\n👋 Installation cancelled")
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ Installation error: {e}")
        sys.exit(1)
