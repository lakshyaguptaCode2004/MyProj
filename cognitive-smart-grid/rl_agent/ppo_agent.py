"""PPO Agent using Stable-Baselines3"""

import numpy as np
from stable_baselines3 import PPO
from stable_baselines3.ppo import MlpPolicy
from stable_baselines3.common.callbacks import EvalCallback, StopTrainingOnRewardThreshold
import os
import torch.nn as nn

class PPODemandResponseAgent:
    """PPO agent for demand response optimization"""
    
    def __init__(self, env, device='cpu', policy_kwargs=None):
        """Initialize PPO agent
        
        Args:
            env: Gymnasium environment
            device: 'cuda' or 'cpu'
            policy_kwargs: Dict for policy network architecture
        """
        self.env = env
        self.device = device
        
        if policy_kwargs is None:
            policy_kwargs = dict(
                net_arch=dict(pi=[256, 256], vf=[256, 256]),
                activation_fn=nn.Tanh
            )
        
        self.model = PPO(
            MlpPolicy,
            env,
            policy_kwargs=policy_kwargs,
            learning_rate=3e-4,
            n_steps=2048,
            batch_size=64,
            n_epochs=10,
            gamma=0.99,
            gae_lambda=0.95,
            clip_range=0.2,
            ent_coef=0.0,
            vf_coef=0.5,
            max_grad_norm=0.5,
            verbose=1,
            device=device
        )
    
    def train(self, total_timesteps=100000, eval_env=None, 
              eval_freq=10000, n_eval_episodes=5):
        """Train agent
        
        Args:
            total_timesteps: Total training steps
            eval_env: Environment for evaluation
            eval_freq: Evaluation frequency
            n_eval_episodes: Episodes per evaluation
        """
        callbacks = []
        
        if eval_env is not None:
            eval_callback = EvalCallback(
                eval_env,
                best_model_save_path="./models/rl_agents/",
                log_path="./outputs/logs/",
                eval_freq=eval_freq,
                n_eval_episodes=n_eval_episodes,
                deterministic=True,
                render=False
            )
            callbacks.append(eval_callback)
        
        print(f"\n🚀 Training PPO agent for {total_timesteps} timesteps...")
        self.model.learn(
            total_timesteps=total_timesteps,
            callback=callbacks,
            log_interval=100
        )
        
        print("✅ Training complete!")
    
    def predict(self, obs, deterministic=True):
        """Predict action"""
        action, _ = self.model.predict(obs, deterministic=deterministic)
        return action
    
    def save(self, path):
        """Save model"""
        os.makedirs(os.path.dirname(path), exist_ok=True)
        self.model.save(path)
        print(f"✓ Saved PPO model to {path}")
    
    def load(self, path):
        """Load model"""
        self.model = PPO.load(path, env=self.env)
        print(f"✓ Loaded PPO model from {path}")
