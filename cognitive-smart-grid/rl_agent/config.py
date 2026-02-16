"""Configuration for RL Agent"""

# Environment Configuration
ENV_MAX_STEPS = 96  # 24 hours * 4 (15-min intervals)
ENV_NUM_APPLIANCES = 5
ENV_SEED = 42

# PPO Configuration
PPO_LEARNING_RATE = 3e-4
PPO_N_STEPS = 2048
PPO_BATCH_SIZE = 64
PPO_N_EPOCHS = 10
PPO_GAMMA = 0.99
PPO_GAE_LAMBDA = 0.95
PPO_CLIP_RANGE = 0.2
PPO_ENT_COEF = 0.0

# MADDPG Configuration
MADDPG_NUM_AGENTS = 3
MADDPG_ACTOR_LR = 1e-4
MADDPG_CRITIC_LR = 5e-4
MADDPG_TAU = 0.001
MADDPG_GAMMA = 0.99
MADDPG_BATCH_SIZE = 64

# Training
TRAINING_EPISODES = 1000
TRAINING_TIMESTEPS = 1000000

# Reward Weights
REWARD_WEIGHTS = {
    'peak': 0.4,
    'cost': 0.3,
    'carbon': 0.3,
    'comfort': 0.2
}

# Model Paths
PPO_MODEL_PATH = "./models/rl_agents/ppo_agent.zip"
MADDPG_MODEL_PATH = "./models/rl_agents/maddpg_agent.pt"

# Device
DEVICE = "auto"  # 'cuda', 'cpu', or 'auto'
