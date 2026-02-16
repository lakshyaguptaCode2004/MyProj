"""Training script for RL agent"""

import sys
sys.path.insert(0, '.')

from rl_agent.environment import SmartGridEnvironment
from rl_agent.ppo_agent import PPODemandResponseAgent
from rl_agent.trainer import RLTrainer

def train_rl_agent():
    """Train RL agent"""
    
    print("\n" + "="*60)
    print("  REINFORCEMENT LEARNING AGENT TRAINING")
    print("="*60)
    
    # Create environment
    print("\n1️⃣  Creating environment...")
    env = SmartGridEnvironment(max_steps=96, num_appliances=5)
    
    # Create agent
    print("\n2️⃣  Initializing PPO agent...")
    agent = PPODemandResponseAgent(env, device='cpu')
    
    # Create trainer
    trainer = RLTrainer(env, agent)
    
    # Train
    print("\n3️⃣  Training agent...")
    rewards = trainer.train_ppo(episodes=100, max_steps=96)
    
    # Save
    print("\n4️⃣  Saving model...")
    agent.save("./models/rl_agents/ppo_agent.zip")
    
    # Save log
    trainer.save_training_log()
    
    print("\n" + "="*60)
    print("  ✅ TRAINING COMPLETE")
    print("="*60 + "\n")

if __name__ == "__main__":
    train_rl_agent()
