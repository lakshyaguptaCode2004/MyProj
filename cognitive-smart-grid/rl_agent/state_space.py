"""State and Action Space Representations"""

import numpy as np
from typing import Dict, List

class StateRepresentation:
    """Convert raw observations to state vectors"""
    
    def __init__(self, state_size=10):
        self.state_size = state_size
        self.scaler_params = None
    
    def normalize_state(self, state: np.ndarray) -> np.ndarray:
        """Normalize state to [0, 1]"""
        state = np.array(state, dtype=np.float32)
        
        # Handle different state components
        if len(state) >= 7:
            # Assume: [load, price, renewable%, temp, hour, day, appliances...]
            normalized = state.copy()
            
            # Load: normalize by typical max (1000 kW)
            normalized[0] = np.clip(normalized[0] / 1000, 0, 1)
            
            # Price: normalize by typical max ($0.5/kWh)
            normalized[1] = np.clip(normalized[1] / 0.5, 0, 1)
            
            # Renewable: already 0-100, normalize to 0-1
            normalized[2] = np.clip(normalized[2] / 100, 0, 1)
            
            # Temperature: normalize around 20°C
            normalized[3] = np.clip((normalized[3] + 20) / 60, 0, 1)
            
            # Hour: 0-23 normalized to 0-1
            normalized[4] = np.clip(normalized[4] / 24, 0, 1)
            
            # Day: 0-6 normalized to 0-1
            normalized[5] = np.clip(normalized[5] / 7, 0, 1)
            
            # Appliances: clip to 0-1
            normalized[6:] = np.clip(normalized[6:], 0, 1)
        
        return normalized[:self.state_size].astype(np.float32)


class ActionRepresentation:
    """Convert action vectors to control signals"""
    
    def __init__(self, num_appliances=5):
        self.num_appliances = num_appliances
    
    def interpret_action(self, action: np.ndarray) -> Dict:
        """Interpret action vector
        
        Args:
            action: Continuous action vector [-1, 1]
        
        Returns:
            Dictionary of appliance control signals
        """
        control = {}
        
        appliance_names = ['hvac', 'ev_charger', 'water_heater', 'pool_pump', 'washer'][:self.num_appliances]
        
        for i, name in enumerate(appliance_names):
            if i < len(action):
                signal = action[i]
                
                # Interpret signal
                if signal < -0.33:
                    control[name] = 'off'
                elif signal > 0.33:
                    control[name] = 'on'
                else:
                    control[name] = 'normal'
        
        return control
    
    def get_action_description(self, control: Dict) -> str:
        """Get human-readable action description"""
        descriptions = []
        
        for appliance, signal in control.items():
            if signal != 'normal':
                descriptions.append(f"{appliance}: {signal}")
        
        return ", ".join(descriptions) if descriptions else "No action"


class RewardFunction:
    """Multi-objective reward calculation"""
    
    def __init__(self, weights=None):
        """
        Args:
            weights: {'peak': 0.4, 'cost': 0.3, 'carbon': 0.3, 'comfort': 0.2}
        """
        self.weights = weights or {
            'peak': 0.4,
            'cost': 0.3,
            'carbon': 0.3,
            'comfort': 0.2
        }
    
    def calculate(self, state: np.ndarray, action: np.ndarray, 
                  next_state: np.ndarray) -> float:
        """Calculate multi-objective reward
        
        Args:
            state: Current state
            action: Action taken
            next_state: Next state
        
        Returns:
            Scalar reward
        """
        reward = 0
        
        # Peak reduction reward (minimize load)
        load_change = next_state[0] - state[0]
        peak_reward = -load_change if load_change > 0 else 0
        reward += self.weights['peak'] * peak_reward
        
        # Cost reward (minimize price * load)
        cost_reduction = (state[1] * state[0]) - (next_state[1] * next_state[0])
        cost_reward = np.clip(cost_reduction, -1, 1)
        reward += self.weights['cost'] * cost_reward
        
        # Carbon reward (maximize renewable %)
        carbon_diff = next_state[2] - state[2]
        carbon_reward = np.clip(carbon_diff / 100, -1, 1)
        reward += self.weights['carbon'] * carbon_reward
        
        # Comfort reward (prefer moderate actions)
        action_magnitude = np.mean(np.abs(action))
        comfort_reward = 1 - action_magnitude
        reward += self.weights['comfort'] * comfort_reward
        
        return float(reward)
