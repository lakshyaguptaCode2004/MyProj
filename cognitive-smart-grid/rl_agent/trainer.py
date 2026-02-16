"""RL Training and Evaluation"""

import numpy as np
from pathlib import Path
import json

class RLTrainer:
    """Train RL agents"""
    
    def __init__(self, env, agent, log_dir="./outputs/logs"):
        self.env = env
        self.agent = agent
        self.log_dir = Path(log_dir)
        self.log_dir.mkdir(parents=True, exist_ok=True)
        self.episode_rewards = []
    
    def train_ppo(self, episodes=100, max_steps=96):
        """Train PPO agent"""
        print(f"\n🤖 Training PPO agent for {episodes} episodes...")
        
        for episode in range(episodes):
            obs, _ = self.env.reset()
            total_reward = 0
            
            for step in range(max_steps):
                action, _ = self.agent.model.predict(obs, deterministic=False)
                obs, reward, terminated, truncated, info = self.env.step(action)
                total_reward += reward
                
                if terminated or truncated:
                    break
            
            self.episode_rewards.append(total_reward)
            
            if (episode + 1) % 10 == 0:
                avg_reward = np.mean(self.episode_rewards[-10:])
                print(f"   Episode {episode+1}/{episodes}, Avg Reward: {avg_reward:.2f}")
        
        print("✅ Training complete!")
        return self.episode_rewards
    
    def train_maddpg(self, episodes=100, max_steps=96):
        """Train MADDPG agents"""
        print(f"\n🤖 Training MADDPG for {episodes} episodes...")
        
        for episode in range(episodes):
            states, _ = self.env.reset()
            episode_rewards = [0] * self.agent.n_agents
            
            for step in range(max_steps):
                # Select actions
                actions = self.agent.select_actions(states)
                
                # Execute actions
                next_states, rewards, dones, infos = self.env.step(actions)
                
                # Update rewards
                for i, reward in enumerate(rewards):
                    episode_rewards[i] += reward
                
                # Update agent
                self.agent.update(states, actions, rewards, next_states)
                
                states = next_states
                
                if any(dones):
                    break
            
            avg_reward = np.mean(episode_rewards)
            self.episode_rewards.append(avg_reward)
            
            if (episode + 1) % 10 == 0:
                print(f"   Episode {episode+1}/{episodes}, Avg Reward: {avg_reward:.2f}")
        
        print("✅ Training complete!")
        return self.episode_rewards
    
    def save_training_log(self):
        """Save training log"""
        log_file = self.log_dir / "training_log.json"
        
        with open(log_file, 'w') as f:
            json.dump({
                'episodes': len(self.episode_rewards),
                'rewards': self.episode_rewards,
                'mean_reward': float(np.mean(self.episode_rewards)),
                'max_reward': float(np.max(self.episode_rewards))
            }, f, indent=2)
        
        print(f"✓ Training log saved to {log_file}")


class RLEvaluator:
    """Evaluate RL agents"""
    
    @staticmethod
    def evaluate(env, agent, episodes=10, max_steps=96):
        """Evaluate agent"""
        episode_rewards = []
        episode_stats = []
        
        for episode in range(episodes):
            obs, _ = env.reset()
            total_reward = 0
            stats = {'peak_loads': [], 'costs': [], 'carbon': []}
            
            for step in range(max_steps):
                action, _ = agent.model.predict(obs,deterministic=True)
                obs, reward, terminated, truncated, info = env.step(action)
                
                total_reward += reward
                
                if terminated or truncated:
                    break
            
            episode_rewards.append(total_reward)
            episode_stats.append(stats)
        
        return {
            'mean_reward': np.mean(episode_rewards),
            'std_reward': np.std(episode_rewards),
            'min_reward': np.min(episode_rewards),
            'max_reward': np.max(episode_rewards)
        }
