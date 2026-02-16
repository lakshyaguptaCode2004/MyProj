"""Isolation Forest for Anomaly Detection"""

import numpy as np
from sklearn.ensemble import IsolationForest
from typing import Tuple

class IsolationForestAnomalyDetector:
    """Anomaly detection using Isolation Forest"""
    
    def __init__(self, contamination=0.1, n_estimators=100, random_state=42):
        """
        Args:
            contamination: Expected proportion of anomalies
            n_estimators: Number of isolation trees
            random_state: Random seed
        """
        self.contamination = contamination
        self.model = IsolationForest(
            contamination=contamination,
            n_estimators=n_estimators,
            random_state=random_state,
            n_jobs=-1
        )
        self.is_fitted = False
    
    def fit(self, X: np.ndarray):
        """Fit model on historical data"""
        self.model.fit(X)
        self.is_fitted = True
        return self
    
    def predict(self, X: np.ndarray) -> np.ndarray:
        """Predict anomalies
        
        Returns:
            Array of -1 (anomaly) and 1 (normal)
        """
        if not self.is_fitted:
            raise ValueError("Model not fitted.")
        return self.model.predict(X)
    
    def score_anomaly(self, X: np.ndarray) -> np.ndarray:
        """Get anomaly scores (lower = more anomalous)"""
        if not self.is_fitted:
            raise ValueError("Model not fitted.")
        return self.model.score_samples(X)
    
    def get_peak_probability(self, X: np.ndarray) -> np.ndarray:
        """Get probability of being anomalous (0-1)"""
        scores = self.score_anomaly(X)
        # Transform to [0, 1]
        min_score = scores.min()
        max_score = scores.max()
        if max_score == min_score:
            return np.zeros_like(scores)
        return (max_score - scores) / (max_score - min_score)
