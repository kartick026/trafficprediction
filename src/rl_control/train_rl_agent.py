# src/rl_control/train_rl_agent.py
import os
import sumo_rl
from stable_baselines3 import PPO

# --- Configuration ---
# TODO: You MUST create these SUMO files for your specific intersection
# Use SUMO's netedit tool or any other method to generate your map and traffic.
NET_FILE = 'data/sumo/vellore.net.xml'
ROUTE_FILE = 'data/sumo/vellore.rou.xml'
MODEL_SAVE_PATH = 'models/rl_agent_ppo/ppo_agent.zip'
def main():
    print("=== RL Agent Training Started ===")
    # --- 1. Create SUMO Environment ---
    # Check if SUMO files exist before creating the environment
    if not (os.path.exists(NET_FILE) and os.path.exists(ROUTE_FILE)):
        print("Error: SUMO network or route file not found.")
        print(f"Please create '{NET_FILE}' and '{ROUTE_FILE}' and place them in the 'data/sumo' directory.")
        return
    
    print(f"✓ Found network file: {NET_FILE}")
    print(f"✓ Found route file: {ROUTE_FILE}")

    env = sumo_rl.env(
        net_file=NET_FILE,
        route_file=ROUTE_FILE,
        use_gui=False,  # Set to True to watch the simulation
        num_seconds=80000,
        yellow_time=4,
        delta_time=5,
        max_green=60
    )
    
    # Convert to Gymnasium environment
    env = env.env

    # --- 2. Instantiate PPO Agent ---
    model = PPO(
        'MlpPolicy',
        env,
        verbose=1,
        gamma=0.95,
        n_steps=256,
        ent_coef=0.01,
        learning_rate=0.0003,
        vf_coef=0.5,
        max_grad_norm=0.5,
        gae_lambda=0.95,
        n_epochs=10,
        clip_range=0.2,
        batch_size=64
    )

    # --- 3. Train the Agent ---
    print("Starting RL agent training...")
    model.learn(total_timesteps=100000) # Increase timesteps for better results

    # --- 4. Save the Agent ---
    os.makedirs(os.path.dirname(MODEL_SAVE_PATH), exist_ok=True)
    model.save(MODEL_SAVE_PATH)
    print(f"RL agent saved to {MODEL_SAVE_PATH}")
    env.close()
if __name__ == '__main__':
    main()

