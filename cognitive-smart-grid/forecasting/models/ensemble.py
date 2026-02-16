"""Ensemble Models for Load Forecasting"""

import numpy as np
import torch
import torch.nn as nn
from sklearn.ensemble import RandomForestRegressor, GradientBoostingRegressor
import pickle

class EnsembleForecaster:
    """Ensemble of LSTM, Transformer, and XGBoost models"""
    
    def __init__(self, lstm_model=None, transformer_model=None, 
                 weights=[0.3, 0.3, 0.4]):
        self.lstm_model = lstm_model
        self.transformer_model = transformer_model
        self.weights = np.array(weights)
        self.weights = self.weights / np.sum(self.weights)  # Normalize
    
    def predict(self, X_lstm, X_transformer, X_sklearn):
        """Combine predictions from all models
        
        Args:
            X_lstm: Input for LSTM
            X_transformer: Input for Transformer
            X_sklearn: Input for sklearn models
        
        Returns:
            Ensemble prediction
        """
        preds = []
        
        if self.lstm_model is not None:
            with torch.no_grad():
                lstm_pred, _ = self.lstm_model(X_lstm)
                lstm_pred = lstm_pred.cpu().numpy()
            preds.append(lstm_pred)
        
        if self.transformer_model is not None:
            with torch.no_grad():
                transformer_pred = self.transformer_model(X_transformer)
                transformer_pred = transformer_pred.cpu().numpy()
            preds.append(transformer_pred)
        
        # Weighted average
        ensemble_pred = np.average(preds, axis=0, weights=self.weights[:len(preds)])
        
        return ensemble_pred
    
    def save(self, path):
        """Save ensemble"""
        torch.save(self.lstm_model.state_dict(), f"{path}/lstm.pt")
        torch.save(self.transformer_model.state_dict(), f"{path}/transformer.pt")
    
    def load(self, path):
        """Load ensemble"""
        self.lstm_model.load_state_dict(torch.load(f"{path}/lstm.pt"))
        self.transformer_model.load_state_dict(torch.load(f"{path}/transformer.pt"))


class StackingEnsemble(nn.Module):
    """Stacking ensemble with meta-learner"""
    
    def __init__(self, base_models, meta_model):
        """
        Args:
            base_models: List of base models (LSTM, Transformer, etc.)
            meta_model: Neural network for combining base predictions
        """
        super().__init__()
        self.base_models = nn.ModuleList(base_models)
        self.meta_model = meta_model
    
    def forward(self, x):
        """Forward pass"""
        # Get predictions from base models
        base_preds = []
        for model in self.base_models:
            if hasattr(model, '__call__'):
                with torch.no_grad():
                    if isinstance(model, tuple):
                        pred, _ = model(x)
                    else:
                        pred = model(x)
                base_preds.append(pred)
        
        # Stack predictions
        stacked = torch.cat(base_preds, dim=1)
        
        # Meta-learner
        final_pred = self.meta_model(stacked)
        
        return final_pred
