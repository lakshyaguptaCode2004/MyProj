"""Configuration for forecasting"""

import torch

# Device
DEVICE = torch.device('cuda' if torch.cuda.is_available() else 'cpu')

# LSTM Configuration
LSTM_INPUT_SIZE = 50
LSTM_HIDDEN_SIZE = 128
LSTM_NUM_LAYERS = 2
LSTM_DROPOUT = 0.2
LSTM_OUTPUT_SIZE = 1

# Transformer Configuration
TRANSFORMER_D_MODEL = 64
TRANSFORMER_NHEAD = 4
TRANSFORMER_NUM_LAYERS = 2
TRANSFORMER_DIM_FEEDFORWARD = 256
TRANSFORMER_DROPOUT = 0.1

# Training Configuration
EPOCHS = 100
BATCH_SIZE = 32
LEARNING_RATE = 0.001
EARLY_STOPPING_PATIENCE = 20
WEIGHT_DECAY = 1e-5

# Model paths
LSTM_MODEL_PATH = "./models/forecasting/lstm_model.pt"
TRANSFORMER_MODEL_PATH = "./models/forecasting/transformer_model.pt"
ENSEMBLE_MODEL_PATH = "./models/forecasting/ensemble_model.pt"

# Ensemble weights
ENSEMBLE_WEIGHTS = [0.3, 0.3, 0.4]  # LSTM, Transformer, Ridge

# Evaluation
SAVE_PREDICTIONS = True
OUTPUT_DIR = "./outputs"
