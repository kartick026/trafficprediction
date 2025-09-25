#!/usr/bin/env python3
"""
SUMO Installation Script for Windows
Automatically downloads and installs SUMO traffic simulator
"""

import os
import sys
import subprocess
import urllib.request
import zipfile
import shutil
from pathlib import Path

def print_banner():
    """Print installation banner"""
    print("=" * 70)
    print("🚦 SUMO TRAFFIC SIMULATOR - WINDOWS INSTALLATION".center(70))
    print("=" * 70)
    print("📥 Downloading and installing SUMO for Windows".center(70))
    print("🔧 Setting up environment variables".center(70))
    print("✅ Verifying installation".center(70))
    print("=" * 70)
    print()

def check_admin_privileges():
    """Check if running with administrator privileges"""
    try:
        import ctypes
        return ctypes.windll.shell32.IsUserAnAdmin()
    except:
        return False

def download_file(url, filename):
    """Download a file from URL"""
    print(f"📥 Downloading {filename}...")
    try:
        urllib.request.urlretrieve(url, filename)
        print(f"✅ Downloaded {filename}")
        return True
    except Exception as e:
        print(f"❌ Failed to download {filename}: {e}")
        return False

def extract_zip(zip_path, extract_to):
    """Extract ZIP file"""
    print(f"📦 Extracting {zip_path}...")
    try:
        with zipfile.ZipFile(zip_path, 'r') as zip_ref:
            zip_ref.extractall(extract_to)
        print(f"✅ Extracted to {extract_to}")
        return True
    except Exception as e:
        print(f"❌ Failed to extract {zip_path}: {e}")
        return False

def add_to_path(path):
    """Add directory to system PATH"""
    print(f"🔧 Adding {path} to PATH...")
    try:
        # Get current PATH
        current_path = os.environ.get('PATH', '')
        
        # Add new path if not already present
        if path not in current_path:
            new_path = f"{current_path};{path}"
            
            # Set environment variable for current session
            os.environ['PATH'] = new_path
            
            # Try to set system-wide PATH (requires admin)
            try:
                subprocess.run([
                    'setx', 'PATH', new_path, '/M'
                ], check=True, capture_output=True)
                print("✅ Added to system PATH (requires admin privileges)")
            except:
                print("⚠️  Added to current session PATH only")
                print("   Please restart your terminal or add manually to system PATH")
        else:
            print("✅ Path already in PATH")
        return True
    except Exception as e:
        print(f"❌ Failed to add to PATH: {e}")
        return False

def set_sumo_home(sumo_path):
    """Set SUMO_HOME environment variable"""
    print(f"🏠 Setting SUMO_HOME to {sumo_path}...")
    try:
        os.environ['SUMO_HOME'] = sumo_path
        
        # Try to set system-wide (requires admin)
        try:
            subprocess.run([
                'setx', 'SUMO_HOME', sumo_path, '/M'
            ], check=True, capture_output=True)
            print("✅ Set SUMO_HOME system-wide")
        except:
            subprocess.run([
                'setx', 'SUMO_HOME', sumo_path
            ], check=True, capture_output=True)
            print("✅ Set SUMO_HOME for current user")
        return True
    except Exception as e:
        print(f"❌ Failed to set SUMO_HOME: {e}")
        return False

def verify_installation():
    """Verify SUMO installation"""
    print("🔍 Verifying SUMO installation...")
    try:
        # Test sumo command
        result = subprocess.run(['sumo', '--version'], 
                              capture_output=True, text=True, timeout=10)
        if result.returncode == 0:
            print("✅ SUMO command works")
            print(f"   Version: {result.stdout.strip()}")
            return True
        else:
            print("❌ SUMO command failed")
            return False
    except Exception as e:
        print(f"❌ SUMO verification failed: {e}")
        return False

def install_sumo():
    """Main installation function"""
    print_banner()
    
    # Check if already installed
    if verify_installation():
        print("✅ SUMO is already installed and working!")
        return True
    
    # Check admin privileges
    if not check_admin_privileges():
        print("⚠️  Running without administrator privileges")
        print("   Some features may require manual setup")
    
    # Create installation directory
    install_dir = Path("C:/sumo")
    bin_dir = install_dir / "bin"
    
    try:
        install_dir.mkdir(exist_ok=True)
        print(f"📁 Installation directory: {install_dir}")
    except Exception as e:
        print(f"❌ Failed to create installation directory: {e}")
        return False
    
    # Download SUMO
    sumo_url = "https://sumo.dlr.de/releases/1.15.0/sumo-win64-1.15.0.zip"
    zip_filename = "sumo-win64-1.15.0.zip"
    
    if not download_file(sumo_url, zip_filename):
        print("❌ Failed to download SUMO")
        return False
    
    # Extract SUMO
    if not extract_zip(zip_filename, str(install_dir)):
        return False
    
    # Clean up zip file
    try:
        os.remove(zip_filename)
        print("🗑️  Cleaned up download file")
    except:
        pass
    
    # Add to PATH
    if not add_to_path(str(bin_dir)):
        print("⚠️  Failed to add to PATH automatically")
        print(f"   Please add {bin_dir} to your system PATH manually")
    
    # Set SUMO_HOME
    if not set_sumo_home(str(install_dir)):
        print("⚠️  Failed to set SUMO_HOME automatically")
        print(f"   Please set SUMO_HOME={install_dir} manually")
    
    # Verify installation
    print("\n🔄 Restarting environment...")
    print("   Please restart your terminal and run: sumo --version")
    
    return True

def create_sumo_config():
    """Create basic SUMO configuration files"""
    print("\n📝 Creating basic SUMO configuration...")
    
    # Create data/sumo directory if it doesn't exist
    sumo_data_dir = Path("data/sumo")
    sumo_data_dir.mkdir(parents=True, exist_ok=True)
    
    # Create a simple network file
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
    
    # Create a simple route file
    route_content = '''<?xml version="1.0" encoding="UTF-8"?>
<routes xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xsi:noNamespaceSchemaLocation="http://sumo.dlr.de/xsd/routes_file.xsd">
    <vType id="car" accel="2.5" decel="4.5" sigma="0.5" length="5" maxSpeed="50"/>
    <route id="route1" edges="edge1 edge2"/>
    <vehicle id="veh0" type="car" route="route1" depart="0"/>
    <vehicle id="veh1" type="car" route="route1" depart="5"/>
</routes>'''
    
    with open(sumo_data_dir / "simple.rou.xml", "w") as f:
        f.write(route_content)
    
    # Create SUMO configuration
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
    
    print("✅ Created basic SUMO configuration files")
    print(f"   Network: {sumo_data_dir}/simple.net.xml")
    print(f"   Routes: {sumo_data_dir}/simple.rou.xml")
    print(f"   Config: {sumo_data_dir}/simple.sumocfg")

def main():
    """Main installation function"""
    try:
        success = install_sumo()
        
        if success:
            create_sumo_config()
            print("\n🎉 SUMO installation completed!")
            print("\n📋 Next steps:")
            print("1. Restart your terminal")
            print("2. Run: sumo --version")
            print("3. Test with: sumo -c data/sumo/simple.sumocfg")
            print("4. Run the complete system: python launch_complete_system.py")
        else:
            print("\n❌ SUMO installation failed")
            print("Please try manual installation from: https://sumo.dlr.de/docs/Downloads.php")
        
        return success
        
    except KeyboardInterrupt:
        print("\n👋 Installation cancelled by user")
        return False
    except Exception as e:
        print(f"\n❌ Installation error: {e}")
        return False

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
