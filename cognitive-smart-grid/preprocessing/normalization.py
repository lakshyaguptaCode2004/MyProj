"""Data Normalization Module"""

import numpy as np
from sklearn.preprocessing import StandardScaler, MinMaxScaler, RobustScaler
import joblib
from pathlib import Path
from typing import Tuple, Union

class Normalizer:
    """Normalize features for ML models"""
    
    def __init__(self, method='standard'):
        """
        Args:
            method: 'standard', 'minmax', or 'robust'
        """
        if method == 'standard':
            self.scaler = StandardScaler()
        elif method == 'minmax':
            self.scaler = MinMaxScaler()
        elif method == 'robust':
            self.scaler = RobustScaler()
        else:
            raise ValueError(f"Unknown method: {method}")
        
        self.is_fitted = False
        self.feature_names = None
    
    def fit(self, X: np.ndarray):
        """Fit scaler on training data"""
        self.scaler.fit(X)
        self.is_fitted = True
        return self
    
    def transform(self, X: np.ndarray) -> np.ndarray:
        """Normalize data"""
        if not self.is_fitted:
            raise ValueError("Scaler not fitted. Call fit() first.")
        return self.scaler.transform(X)
    
    def fit_transform(self, X: np.ndarray) -> np.ndarray:
        """Fit and transform"""
        self.fit(X)
        return self.transform(X)
    
    def inverse_transform(self, X_norm: np.ndarray) -> np.ndarray:
        """Denormalize data"""
        if not self.is_fitted:
            raise ValueError("Scaler not fitted.")
        return self.scaler.inverse_transform(X_norm)
    
    def save(self, path: str):
        """Save scaler"""
        Path(path).parent.mkdir(parents=True, exist_ok=True)
        joblib.dump(self.scaler, path)
    
    def load(self, path: str):
        """Load scaler"""
        self.scaler = joblib.load(path)
        self.is_fitted = True
        return self


class TargetNormalizer:
    """Normalize target variable separately"""
    
    def __init__(self, method='standard'):
        self.normalizer = Normalizer(method)
    
    def fit(self, y: np.ndarray):
        """Fit on target"""
        self.normalizer.fit(y.reshape(-1, 1))
        return self
    
    def transform(self, y: np.ndarray) -> np.ndarray:
        """Normalize target"""
        return self.normalizer.transform(y.reshape(-1, 1)).flatten()
    
    def fit_transform(self, y: np.ndarray) -> np.ndarray:
        """Fit and transform target"""
        self.fit(y)
        return self.transform(y)
    
    def inverse_transform(self, y_norm: np.ndarray) -> np.ndarray:
        """Denormalize target"""
        return self.normalizer.inverse_transform(
            y_norm.reshape(-1, 1)
        ).flatten()
    
    def save(self, path: str):
        """Save normalizer"""
        self.normalizer.save(path)
    
    def load(self, path: str):
        """Load normalizer"""
        self.normalizer.load(path)
        return self

