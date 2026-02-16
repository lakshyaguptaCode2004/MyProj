"""Smart Grid Environment for RL"""

import gymnasium as gym
from gymnasium import spaces
import numpy as np
from typing import Dict, Tuple

class SmartGridEnvironment(gym.Env):
    """Custom Gym environment for demand response optimization"""
    
    metadata = {'render_modes': ['human']}
    
    def __init__(self, max_steps=96, num_appliances=5):
        """Initialize environment
        
        Args:
            max_steps: Time steps per episode (15-min intervals, so 96 = 1 day)
            num_appliances: Number of controllable appliances
        """
        super().__init__()
        
        self.max_steps = max_steps
        self.num_appliances = num_appliances
        self.current_step = 0
        
        # State space: [load, price, renewable%, temp, hour, day, appliance_states]
        self.state_size = 7 + num_appliances
        self.observation_space = spaces.Box(
            low=0, high=1,
            shape=(self.state_size,),
            dtype=np.float32
        )
        
        # Action space: For each appliance, {-1: off, 0: normal, 1: on}
        self.action_space = spaces.MultiDiscrete([3] * num_appliances)
        
        # Initialize state
        self.state = None
        self.episode_stats = {
            'total_load': 0,
            'total_cost': 0,
            'total_carbon': 0,
            'violations': 0
        }
    
    def reset(self, seed=None, options=None):
        """Reset environment"""
        super().reset(seed=seed)
        
        self.current_step = 0
        self.episode_stats = {
            'total_load': 0,
            'total_cost': 0,
            'total_carbon': 0,
            'violations': 0
        }
        
        # Random initial state
        self.state = self._get_random_state()
        
        return self.state, {}
    
    def step(self, action: np.ndarray) -> Tuple:
        """Execute action
        
        Returns:
            obs, reward, terminated, truncated, info
        """
        # Apply action constraints
        self.state = self._apply_action(action)
        
        # Calculate reward
        reward = self._calculate_reward(action)
        
        # Update step
        self.current_step += 1
        truncated = self.current_step >= self.max_steps
        terminated = False
        
        info = {
            'episode_stats': self.episode_stats.copy(),
            'step': self.current_step
        }
        
        return self.state, reward, terminated, truncated, info
    
    def _get_random_state(self) -> np.ndarray:
        """Generate random state"""
        base_state = np.random.rand(7)
        appliance_states = np.random.choice([0, 0.5, 1], size=self.num_appliances)
        return np.concatenate([base_state, appliance_states]).astype(np.float32)
    
    def _apply_action(self, action: np.ndarray) -> np.ndarray:
        """Apply action to environment and get new state"""
        new_state = self.state.copy()
        
        # Simulate effect of actions on appliances
        for i, a in enumerate(action):
            if a == 0:  # Off
                new_state[7 + i] = 0
            elif a == 1:  # Normal
                new_state[7 + i] = 0.5
            elif a == 2:  # On
                new_state[7 + i] = 1
        
        # Update load based on appliance states
        appliance_load = np.sum(new_state[7:])
        new_state[0] = np.clip(new_state[0] + appliance_load * 0.1, 0, 1)
        
        # Update hour
        new_state[4] = ((new_state[4] * 24 + 0.25) % 24) / 24
        
        self.state = new_state
        return new_state
    
    def _calculate_reward(self, action: np.ndarray) -> float:
        """Calculate multi-objective reward"""
        # Reward components
        peak_reduction = -self.state[0]  # Minimize load
        cost_reduction = -(self.state[1] * self.state[0])  # Minimize cost
        carbon_reduction = self.state[2]  # Maximize renewable
        
        # Weighted sum
        reward = (
            0.4 * peak_reduction +
            0.3 * cost_reduction +
            0.3 * carbon_reduction
        )
        
        # Penalty for comfort violations
        comfort_penalty = np.sum(np.abs(action - 1)) * -0.1  # Prefer action=1
        reward += comfort_penalty
        
        return float(reward)
    
    def render(self, mode='human'):
        """Render environment"""
        print(f"Step {self.current_step}: "
              f"Load={self.state[0]:.2f}, "
              f"Price={self.state[1]:.2f}, "
              f"Renewable={self.state[2]:.1%}")


class MultiAgentSmartGridEnvironment(gym.Env):
    """Multi-agent environment for MADDPG"""
    
    def __init__(self, num_agents=3, max_steps=96):
        """Initialize multi-agent environment
        
        Args:
            num_agents: Number of agents (different building areas)
            max_steps: Time steps per episode
        """
        super().__init__()
        
        self.num_agents = num_agents
        self.max_steps = max_steps
        self.current_step = 0
        
        # Each agent controls appliances in its area
        self.agent_envs = [
            SmartGridEnvironment(max_steps, num_appliances=3)
            for _ in range(num_agents)
        ]
    
    def reset(self, seed=None, options=None):
        """Reset all agents"""
        states = []
        for env in self.agent_envs:
            state, _ = env.reset(seed=seed)
            states.append(state)
        
        self.current_step = 0
        return states
    
    def step(self, actions: list) -> Tuple:
        """Execute actions for all agents
        
        Args:
            actions: List of actions for each agent
        """
        rewards = []
        dones = []
        states = []
        infos = []
        
        for i, (env, action) in enumerate(zip(self.agent_envs, actions)):
            obs, reward, terminated, truncated, info = env.step(action)
            states.append(obs)
            rewards.append(reward)
            dones.append(terminated or truncated)
            infos.append(info)
        
        self.current_step += 1
        
        return states, rewards, dones, infos
