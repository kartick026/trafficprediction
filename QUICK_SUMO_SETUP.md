# 🚦 Quick SUMO Setup for Windows

## Manual Installation (5 minutes)

### Step 1: Download SUMO
1. Go to: https://sumo.dlr.de/docs/Downloads.php
2. Download: `sumo-win64-1.15.0.zip` (~50MB)

### Step 2: Extract SUMO
1. Create folder: `C:\sumo`
2. Extract the zip file to `C:\sumo`
3. You should have: `C:\sumo\bin\sumo.exe`

### Step 3: Set Environment Variables
**Option A: PowerShell (Recommended)**
```powershell
# Run PowerShell as Administrator
$env:Path += ";C:\sumo\bin"
setx PATH "$env:Path" /M
setx SUMO_HOME "C:\sumo" /M
```

**Option B: System Properties**
1. Right-click "This PC" → Properties
2. Advanced System Settings → Environment Variables
3. Add to PATH: `C:\sumo\bin`
4. Add new variable: `SUMO_HOME=C:\sumo`

### Step 4: Test Installation
```bash
# Restart your terminal, then run:
sumo --version
```

### Step 5: Run Complete System
```bash
python launch_complete_system.py
```

## Troubleshooting

### "sumo not found"
- Restart your terminal
- Check if `C:\sumo\bin` is in PATH
- Try: `C:\sumo\bin\sumo.exe --version`

### Permission denied
- Run PowerShell as Administrator
- Use the `setx` commands with `/M` flag

### Still not working?
- Check: `echo $env:PATH`
- Check: `echo $env:SUMO_HOME`
- Restart your computer

## Quick Test
```bash
python test_sumo.py
```

## Success!
Once SUMO is working:
1. Run: `python launch_complete_system.py`
2. Open: http://localhost:3000
3. Navigate to "3D Traffic View"
4. Click "Start Simulation"
