"""Autoencoder for Anomaly Detection"""

import torch
import torch.nn as nn
import numpy as np
from typing import Tuple

class AnomalyAutoencoder(nn.Module):
    """Autoencoder for time series anomaly detection"""
    
    def __init__(self, input_size, hidden_sizes=[64, 32]):
        super().__init__()
        
        # Encoder
        encoder_layers = []
        prev_size = input_size
        
        for hidden_size in hidden_sizes:
            encoder_layers.append(nn.Linear(prev_size, hidden_size))
            encoder_layers.append(nn.ReLU())
            encoder_layers.append(nn.Dropout(0.1))
            prev_size = hidden_size
        
        self.encoder = nn.Sequential(*encoder_layers)
        self.bottleneck_size = hidden_sizes[-1]
        
        # Decoder
        decoder_layers = []
        prev_size = hidden_sizes[-1]
        
        for hidden_size in reversed(hidden_sizes[:-1]):
            decoder_layers.append(nn.Linear(prev_size, hidden_size))
            decoder_layers.append(nn.ReLU())
            decoder_layers.append(nn.Dropout(0.1))
            prev_size = hidden_size
        
        decoder_layers.append(nn.Linear(prev_size, input_size))
        self.decoder = nn.Sequential(*decoder_layers)
    
    def forward(self, x):
        """Forward pass"""
        encoded = self.encoder(x)
        decoded = self.decoder(encoded)
        return decoded
    
    def get_reconstruction_error(self, x):
        """Get reconstruction error"""
        with torch.no_grad():
            x_recon = self.forward(x)
            error = torch.mean((x - x_recon) ** 2, dim=1)
        return error.cpu().numpy()


class AutoencoderAnomalyDetector:
    """Anomaly detection using Autoencoder"""
    
    def __init__(self, input_size, hidden_sizes=[64, 32], device='cpu'):
        self.input_size = input_size
        self.device = device
        self.model = AnomalyAutoencoder(input_size, hidden_sizes).to(device)
        self.threshold = None
        self.is_trained = False
    
    def train(self, X_train: np.ndarray, 
              epochs: int = 50, batch_size: int = 32,
              learning_rate: float = 0.001):
        """Train autoencoder on normal data"""
        optimizer = torch.optim.Adam(self.model.parameters(), lr=learning_rate)
        criterion = nn.MSELoss()
        
        X_tensor = torch.FloatTensor(X_train)
        dataset_size = len(X_train)
        
        for epoch in range(epochs):
            total_loss = 0
            
            for i in range(0, dataset_size, batch_size):
                batch = X_tensor[i:i+batch_size].to(self.device)
                
                optimizer.zero_grad()
                output = self.model(batch)
                loss = criterion(output, batch)
                loss.backward()
                optimizer.step()
                
                total_loss += loss.item()
            
            if (epoch + 1) % 10 == 0:
                print(f"   Epoch {epoch+1}/{epochs}, Loss: {total_loss:.4f}")
        
        # Calculate reconstruction errors
        X_tensor = X_tensor.to(self.device)
        errors = self.model.get_reconstruction_error(X_tensor)
        self.threshold = np.percentile(errors, 95)  # 95th percentile
        
        self.is_trained = True
        print(f"✅ Training complete. Threshold: {self.threshold:.4f}")
    
    def predict(self, X: np.ndarray) -> np.ndarray:
        """Predict anomalies"""
        if not self.is_trained:
            raise ValueError("Model not trained.")
        
        X_tensor = torch.FloatTensor(X).to(self.device)
        errors = self.model.get_reconstruction_error(X_tensor)
        return errors > self.threshold
    
    def get_anomaly_scores(self, X: np.ndarray) -> np.ndarray:
        """Get anomaly scores"""
        X_tensor = torch.FloatTensor(X).to(self.device)
        return self.model.get_reconstruction_error(X_tensor)
