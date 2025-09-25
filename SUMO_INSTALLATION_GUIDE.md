# 🚦 SUMO Installation Guide for Windows

## Quick Installation Steps

### Option 1: Direct Download (Recommended)

1. **Download SUMO**
   - Go to: https://sumo.dlr.de/docs/Downloads.php
   - Download: `sumo-win64-1.15.0.zip`
   - File size: ~50MB

2. **Extract SUMO**
   - Create folder: `C:\sumo`
   - Extract the zip file to `C:\sumo`
   - You should have: `C:\sumo\bin\sumo.exe`

3. **Add to PATH**
   - Open System Properties → Environment Variables
   - Add `C:\sumo\bin` to your PATH
   - Or run in PowerShell (as admin):
   ```powershell
   $env:Path += ";C:\sumo\bin"
   setx PATH "$env:Path" /M
   ```

4. **Set SUMO_HOME**
   - Set environment variable: `SUMO_HOME=C:\sumo`
   - Or run in PowerShell:
   ```powershell
   $env:SUMO_HOME = "C:\sumo"
   setx SUMO_HOME "C:\sumo" /M
   ```

5. **Verify Installation**
   ```bash
   sumo --version
   ```

### Option 2: Using Chocolatey (if you have it)

```powershell
choco install sumo
```

### Option 3: Using Scoop (if you have it)

```powershell
scoop install sumo
```

## Test Installation

After installation, test with:

```bash
# Check version
sumo --version

# Test with GUI
sumo-gui

# Test with our system
python launch_complete_system.py
```

## Troubleshooting

### SUMO not found in PATH
- Restart your terminal/command prompt
- Check if `C:\sumo\bin` is in your PATH
- Try running: `C:\sumo\bin\sumo.exe --version`

### SUMO_HOME not set
- Set it manually: `setx SUMO_HOME "C:\sumo"`
- Restart your terminal

### Permission issues
- Run PowerShell as Administrator
- Use the `setx` commands with `/M` flag

## Quick Test Script

Create `test_sumo.py`:

```python
import subprocess
import sys

def test_sumo():
    try:
        result = subprocess.run(['sumo', '--version'], 
                              capture_output=True, text=True)
        if result.returncode == 0:
            print(f"✅ SUMO working: {result.stdout.strip()}")
            return True
        else:
            print("❌ SUMO command failed")
            return False
    except FileNotFoundError:
        print("❌ SUMO not found in PATH")
        return False

if __name__ == "__main__":
    test_sumo()
```

Run: `python test_sumo.py`

## Next Steps

Once SUMO is installed:

1. **Test the complete system:**
   ```bash
   python launch_complete_system.py
   ```

2. **Access the web interface:**
   - Open: http://localhost:3000
   - Navigate to "3D Traffic View"

3. **Start SUMO simulation:**
   - Click "Start Simulation" in the web interface
   - Watch real-time 3D traffic visualization

## System Requirements

- **Windows 10/11** (64-bit)
- **Python 3.8+**
- **Node.js 18+**
- **SUMO 1.15+**
- **WebGL-capable browser**

## Support

If you encounter issues:

1. Check the SUMO documentation: https://sumo.dlr.de/docs/
2. Verify all environment variables are set
3. Restart your terminal after installation
4. Run the test script to verify installation
