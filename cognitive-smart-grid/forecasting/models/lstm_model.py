"""LSTM Model with Attention for Load Forecasting"""

import torch
import torch.nn as nn
import numpy as np

class LSTMForecaster(nn.Module):
    """LSTM with Attention Mechanism"""
    
    def __init__(self, input_size, hidden_size=128, num_layers=2, dropout=0.2, output_size=1):
        super().__init__()
        
        self.input_size = input_size
        self.hidden_size = hidden_size
        self.num_layers = num_layers
        self.output_size = output_size
        
        # LSTM layer
        self.lstm = nn.LSTM(
            input_size=input_size,
            hidden_size=hidden_size,
            num_layers=num_layers,
            dropout=dropout if num_layers > 1 else 0,
            batch_first=True
        )
        
        # Attention mechanism
        self.attention = nn.Sequential(
            nn.Linear(hidden_size, hidden_size),
            nn.Tanh(),
            nn.Linear(hidden_size, 1),
            nn.Softmax(dim=1)
        )
        
        # Fully connected layers
        self.fc = nn.Sequential(
            nn.Linear(hidden_size, 64),
            nn.ReLU(),
            nn.Dropout(dropout),
            nn.Linear(64, output_size)
        )
    
    def forward(self, x):
        """Forward pass
        
        Args:
            x: (batch_size, seq_len, input_size)
        
        Returns:
            pred: (batch_size, output_size)
            attention_weights: (batch_size, seq_len)
        """
        # LSTM
        lstm_out, (hidden, cell) = self.lstm(x)  # (batch, seq_len, hidden_size)
        
        # Attention weights
        attention_scores = self.attention(lstm_out)  # (batch, seq_len, 1)
        attention_weights = attention_scores.squeeze(-1)  # (batch, seq_len)
        
        # Weighted sum
        context = torch.sum(
            attention_weights.unsqueeze(-1) * lstm_out, dim=1
        )  # (batch, hidden_size)
        
        # Prediction
        pred = self.fc(context)
        
        return pred, attention_weights


class BidirectionalLSTM(nn.Module):
    """Bidirectional LSTM for better temporal understanding"""
    
    def __init__(self, input_size, hidden_size=128, num_layers=2, dropout=0.2, output_size=1):
        super().__init__()
        
        self.lstm = nn.LSTM(
            input_size=input_size,
            hidden_size=hidden_size,
            num_layers=num_layers,
            dropout=dropout if num_layers > 1 else 0,
            batch_first=True,
            bidirectional=True
        )
        
        self.attention = nn.Sequential(
            nn.Linear(hidden_size * 2, hidden_size),
            nn.Tanh(),
            nn.Linear(hidden_size, 1),
            nn.Softmax(dim=1)
        )
        
        self.fc = nn.Sequential(
            nn.Linear(hidden_size * 2, 128),
            nn.ReLU(),
            nn.Dropout(dropout),
            nn.Linear(128, 64),
            nn.ReLU(),
            nn.Linear(64, output_size)
        )
    
    def forward(self, x):
        lstm_out, _ = self.lstm(x)
        
        attention_scores = self.attention(lstm_out)
        attention_weights = attention_scores.squeeze(-1)
        
        context = torch.sum(
            attention_weights.unsqueeze(-1) * lstm_out, dim=1
        )
        
        pred = self.fc(context)
        
        return pred, attention_weights
