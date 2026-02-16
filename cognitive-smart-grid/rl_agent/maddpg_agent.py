"""MADDPG Agent for Multi-Agent RL"""

import numpy as np
import torch
import torch.nn as nn
from typing import List, Tuple

class Actor(nn.Module):
    """Actor network for MADDPG"""
    
    def __init__(self, state_size, action_size, hidden_size=128):
        super().__init__()
        self.fc1 = nn.Linear(state_size, hidden_size)
        self.fc2 = nn.Linear(hidden_size, hidden_size)
        self.fc3 = nn.Linear(hidden_size, action_size)
    
    def forward(self, state):
        x = torch.relu(self.fc1(state))
        x = torch.relu(self.fc2(x))
        x = torch.tanh(self.fc3(x))
        return x


class Critic(nn.Module):
    """Critic network for MADDPG"""
    
    def __init__(self, state_size, action_size, hidden_size=128, n_agents=1):
        super().__init__()
        self.fc1 = nn.Linear(state_size * n_agents + action_size * n_agents, hidden_size)
        self.fc2 = nn.Linear(hidden_size, hidden_size)
        self.fc3 = nn.Linear(hidden_size, 1)
    
    def forward(self, states, actions):
        x = torch.cat([states, actions], dim=1)
        x = torch.relu(self.fc1(x))
        x = torch.relu(self.fc2(x))
        x = self.fc3(x)
        return x


class MADDPGAgent:
    """Multi-Agent DDPG Agent"""
    
    def __init__(self, state_size, action_size, n_agents=3, device='cpu'):
        """Initialize MADDPG agent
        
        Args:
            state_size: State dimension
            action_size: Action dimension
            n_agents: Number of agents
            device: 'cuda' or 'cpu'
        """
        self.n_agents = n_agents
        self.state_size = state_size
        self.action_size = action_size
        self.device = device
        
        # Create actors and critics for each agent
        self.actors = [
            Actor(state_size, action_size).to(device)
            for _ in range(n_agents)
        ]
        
        self.target_actors = [
            Actor(state_size, action_size).to(device)
            for _ in range(n_agents)
        ]
        
        # Centralized critic
        self.critic = Critic(state_size, action_size, n_agents=n_agents).to(device)
        self.target_critic = Critic(state_size, action_size, n_agents=n_agents).to(device)
        
        # Copy parameters
        for actor, target_actor in zip(self.actors, self.target_actors):
            self._hard_update(actor, target_actor)
        
        self._hard_update(self.critic, self.target_critic)
        
        # Optimizers
        self.actor_optimizers = [
            torch.optim.Adam(actor.parameters(), lr=1e-4)
            for actor in self.actors
        ]
        
        self.critic_optimizer = torch.optim.Adam(
            self.critic.parameters(), lr=5e-4
        )
        
        self.tau = 0.001  # Soft update coefficient
    
    def select_actions(self, states: List[np.ndarray]) -> List[np.ndarray]:
        """Select actions for all agents"""
        actions = []
        
        for i, (actor, state) in enumerate(zip(self.actors, states)):
            state_tensor = torch.FloatTensor(state).unsqueeze(0).to(self.device)
            
            with torch.no_grad():
                action = actor(state_tensor).cpu().numpy().squeeze()
            
            actions.append(action)
        
        return actions
    
    def update(self, states: List[np.ndarray], actions: List[np.ndarray],
               rewards: List[float], next_states: List[np.ndarray]):
        """Update agents
        
        Args:
            states: List of current states
            actions: List of taken actions
            rewards: List of rewards
            next_states: List of next states
        """
        # Update critic
        self._update_critic(states, actions, rewards, next_states)
        
        # Update actors
        for i in range(self.n_agents):
            self._update_actor(i, states)
        
        # Soft update target networks
        for actor, target_actor in zip(self.actors, self.target_actors):
            self._soft_update(actor, target_actor)
        
        self._soft_update(self.critic, self.target_critic)
    
    def _update_critic(self, states, actions, rewards, next_states):
        """Update centralized critic"""
        # Get next actions from target actors
        next_actions = []
        for i, next_state in enumerate(next_states):
            state_tensor = torch.FloatTensor(next_state).unsqueeze(0).to(self.device)
            with torch.no_grad():
                next_action = self.target_actors[i](state_tensor)
            next_actions.append(next_action)
        
        # Concatenate all states and actions
        states_tensor = torch.cat([
            torch.FloatTensor(s).unsqueeze(0) for s in states
        ], dim=1).to(self.device)
        
        next_states_tensor = torch.cat([
            torch.FloatTensor(s).unsqueeze(0) for s in next_states
        ], dim=1).to(self.device)
        
        actions_tensor = torch.cat([
            torch.FloatTensor(a).unsqueeze(0) for a in actions
        ], dim=1).to(self.device)
        
        next_actions_tensor = torch.cat(next_actions, dim=1)
        
        # Compute target Q value
        with torch.no_grad():
            target_q = self.target_critic(next_states_tensor, next_actions_tensor)
            target_q = torch.FloatTensor(rewards).unsqueeze(1).to(self.device) + 0.99 * target_q
        
        # Compute current Q value
        current_q = self.critic(states_tensor, actions_tensor)
        
        # Critic loss
        critic_loss = nn.MSELoss()(current_q, target_q)
        
        self.critic_optimizer.zero_grad()
        critic_loss.backward()
        torch.nn.utils.clip_grad_norm_(self.critic.parameters(), 1.0)
        self.critic_optimizer.step()
    
    def _update_actor(self, agent_id, states):
        """Update individual actor"""
        states_tensor = torch.cat([
            torch.FloatTensor(s).unsqueeze(0) for s in states
        ], dim=1).to(self.device)
        
        # Get current actions from all agents
        current_actions = []
        for i, actor in enumerate(self.actors):
            if i == agent_id:
                action = actor(torch.FloatTensor(states[i]).unsqueeze(0).to(self.device))
            else:
                with torch.no_grad():
                    action = actor(torch.FloatTensor(states[i]).unsqueeze(0).to(self.device))
            current_actions.append(action)
        
        current_actions_tensor = torch.cat(current_actions, dim=1)
        
        # Actor loss (deterministic policy gradient)
        actor_loss = -self.critic(states_tensor, current_actions_tensor).mean()
        
        self.actor_optimizers[agent_id].zero_grad()
        actor_loss.backward()
        torch.nn.utils.clip_grad_norm_(self.actors[agent_id].parameters(), 1.0)
        self.actor_optimizers[agent_id].step()
    
    def _soft_update(self, source, target, tau=None):
        """Soft update target network"""
        tau = tau or self.tau
        for source_param, target_param in zip(source.parameters(), target.parameters()):
            target_param.data.copy_(
                tau * source_param.data + (1.0 - tau) * target_param.data
            )
    
    def _hard_update(self, source, target):
        """Hard update target network"""
        for source_param, target_param in zip(source.parameters(), target.parameters()):
            target_param.data.copy_(source_param.data)
