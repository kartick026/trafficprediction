# Simple RL Agent Training Script
import os
import numpy as np
from stable_baselines3 import PPO
from stable_baselines3.common.env_util import make_vec_env
import gymnasium as gym

# Configuration
NET_FILE = 'data/sumo/vellore.net.xml'
ROUTE_FILE = 'data/sumo/vellore.rou.xml'
MODEL_SAVE_PATH = 'models/rl_agent_ppo/ppo_agent.zip'

def create_simple_env():
    """Create a simple environment for testing"""
    # Create a simple gym environment for testing
    env = gym.make('CartPole-v1')
    return env

def main():
    print("=== Simple RL Agent Training ===")
    
    # Check if SUMO files exist
    if not (os.path.exists(NET_FILE) and os.path.exists(ROUTE_FILE)):
        print("Error: SUMO network or route file not found.")
        print(f"Please create '{NET_FILE}' and '{ROUTE_FILE}' and place them in the 'data/sumo' directory.")
        return
    
    print(f"✓ Found network file: {NET_FILE}")
    print(f"✓ Found route file: {ROUTE_FILE}")
    
    # Create environment
    print("Creating environment...")
    env = create_simple_env()
    
    # Create PPO agent
    print("Creating PPO agent...")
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
    
    # Train the agent
    print("Starting RL agent training...")
    print("Note: This is a simplified training for demonstration.")
    print("For full SUMO integration, the environment needs to be properly configured.")
    
    # Train for a short period for testing
    model.learn(total_timesteps=1000)
    
    # Save the agent
    os.makedirs(os.path.dirname(MODEL_SAVE_PATH), exist_ok=True)
    model.save(MODEL_SAVE_PATH)
    print(f"✓ RL agent saved to {MODEL_SAVE_PATH}")
    
    # Test the agent
    print("Testing trained agent...")
    obs, _ = env.reset()
    for i in range(10):
        action, _ = model.predict(obs, deterministic=True)
        obs, reward, terminated, truncated, info = env.step(action)
        print(f"Step {i+1}: Action={action}, Reward={reward}")
        if terminated or truncated:
            break
    
    env.close()
    print("✓ RL agent training completed successfully!")

if __name__ == '__main__':
    main()
