"""
SUMO Traffic Simulation Runner

This script loads a pre-trained PPO agent and runs the SUMO simulation in GUI mode.
It's designed to be called from the Streamlit web application.
"""

import os
import sys
import sumo_rl
from stable_baselines3 import PPO

# --- Configuration ---
# These paths must match your existing project structure
NET_FILE = os.path.join('data', 'sumo', 'vellore.net.xml')
ROUTE_FILE = os.path.join('data', 'sumo', 'vellore.rou.xml')
MODEL_SAVE_PATH = os.path.join('models', 'rl_agent_ppo', 'ppo_agent.zip')

def run_simulation():
    """
    Loads a pre-trained PPO agent and runs the SUMO simulation with a GUI.
    """
    print("🚦 Starting AI Traffic Management Simulation...")
    print("=" * 60)
    
    # Check if all necessary files exist
    required_files = [NET_FILE, ROUTE_FILE, MODEL_SAVE_PATH]
    missing_files = [f for f in required_files if not os.path.exists(f)]
    
    if missing_files:
        print("❌ Error: Required files are missing:")
        for file in missing_files:
            print(f"   • {file}")
        print("\nPlease ensure all files exist before running the simulation.")
        return False
    
    print("✅ All required files found:")
    print(f"   • Network: {NET_FILE}")
    print(f"   • Routes: {ROUTE_FILE}")
    print(f"   • Model: {MODEL_SAVE_PATH}")
    
    try:
        print("\n🌐 Creating SUMO environment...")
        # Create the SUMO environment with the GUI enabled
        env = sumo_rl.env(
            net_file=NET_FILE,
            route_file=ROUTE_FILE,
            use_gui=True,  # Enable GUI for visualization
            num_seconds=10000,  # Set a duration for the simulation
            yellow_time=4,
            delta_time=5,
            max_green=60
        )
        
        print("✅ SUMO environment created successfully")
        
        print("\n🤖 Loading trained PPO agent...")
        # Load the trained model
        model = PPO.load(MODEL_SAVE_PATH)
        print("✅ PPO agent loaded successfully")
        
        print("\n🎮 Starting simulation with AI-controlled traffic signals...")
        print("   The SUMO GUI window should open shortly.")
        print("   You can observe the AI agent controlling traffic signals in real-time.")
        
        # Run the simulation with the trained agent
        obs, _ = env.reset()
        done = False
        step_count = 0
        
        while not done and step_count < 2000:  # Limit steps to prevent infinite loops
            action, _ = model.predict(obs, deterministic=True)
            obs, reward, terminated, truncated, info = env.step(action)
            done = terminated or truncated
            step_count += 1
            
            # Print progress every 100 steps
            if step_count % 100 == 0:
                print(f"   Step {step_count}: AI agent controlling traffic signals...")
        
        print(f"\n✅ Simulation completed after {step_count} steps")
        print("🎯 AI agent successfully controlled traffic signals throughout the simulation")
        
        env.close()
        print("🚦 Simulation finished. SUMO GUI window closed.")
        return True
        
    except Exception as e:
        print(f"❌ Error during simulation: {e}")
        print("\nTroubleshooting tips:")
        print("1. Ensure SUMO is installed and SUMO_HOME is set")
        print("2. Check that all required files exist")
        print("3. Verify the PPO model is properly trained")
        return False

if __name__ == '__main__':
    success = run_simulation()
    if success:
        print("\n🎉 Simulation completed successfully!")
    else:
        print("\n💥 Simulation failed. Please check the error messages above.")
        sys.exit(1)
