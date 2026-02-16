"""Probabilistic Peak Detection using Gaussian Mixture Models"""

import numpy as np
from sklearn.mixture import GaussianMixture
from sklearn.preprocessing import StandardScaler
from typing import Tuple

class ProbabilisticPeakDetector:
    """Detect peaks using probabilistic methods"""
    
    def __init__(self, n_components=2, contamination=0.1):
        self.n_components = n_components
        self.contamination = contamination
        self.gmm = GaussianMixture(n_components=n_components, random_state=42)
        self.scaler = StandardScaler()
        self.is_fitted = False
    
    def fit(self, X: np.ndarray):
        """Fit GMM on historical data
        
        Args:
            X: (n_samples, n_features) array
        """
        X_scaled = self.scaler.fit_transform(X.reshape(-1, 1))
        self.gmm.fit(X_scaled)
        self.is_fitted = True
        return self
    
    def score_anomaly(self, X: np.ndarray) -> np.ndarray:
        """Calculate anomaly score using negative log probability
        
        Args:
            X: (n_samples,) array
        
        Returns:
            Anomaly scores (lower = more normal, higher = more anomalous)
        """
        if not self.is_fitted:
            raise ValueError("Detector not fitted. Call fit() first.")
        
        X_scaled = self.scaler.transform(X.reshape(-1, 1))
        scores = -self.gmm.score_samples(X_scaled)
        return scores
    
    def predict(self, X: np.ndarray, threshold: float = None) -> np.ndarray:
        """Predict anomalies
        
        Args:
            X: Input data
            threshold: Anomaly threshold (if None, use contamination rate)
        
        Returns:
            Boolean array (True = peak/anomaly)
        """
        scores = self.score_anomaly(X)
        
        if threshold is None:
            threshold = np.percentile(scores, 100 * (1 - self.contamination))
        
        return scores > threshold
    
    def get_peak_probability(self, X: np.ndarray) -> np.ndarray:
        """Get probability of being a peak (0-1)"""
        scores = self.score_anomaly(X)
        # Normalize to [0, 1]
        min_score, max_score = scores.min(), scores.max()
        if max_score == min_score:
            probs = np.zeros_like(scores)
        else:
            probs = (scores - min_score) / (max_score - min_score)
        return probs


class StatisticalPeakDetector:
    """Statistical peak detection using z-score"""
    
    def __init__(self, window_size=96, threshold_std=2.5):
        """
        Args:
            window_size: Size of rolling window
            threshold_std: Number of standard deviations for threshold
        """
        self.window_size = window_size
        self.threshold_std = threshold_std
    
    def detect_peaks(self, X: np.ndarray) -> Tuple[np.ndarray, np.ndarray]:
        """Detect peaks using rolling statistics
        
        Args:
            X: Input time series
        
        Returns:
            is_peak: Boolean array
            scores: Anomaly scores
        """
        mean = np.convolve(X, np.ones(self.window_size)/self.window_size, mode='same')
        std = np.array([
            np.std(X[max(0, i-self.window_size):i+self.window_size])
            for i in range(len(X))
        ])
        
        # Z-score
        scores = (X - mean) / (std + 1e-8)
        
        is_peak = np.abs(scores) > self.threshold_std
        
        return is_peak, np.abs(scores)


class RangeBasedPeakDetector:
    """Simple range-based peak detection"""
    
    def __init__(self, percentile=90):
        self.percentile = percentile
        self.threshold = None
    
    def fit(self, X: np.ndarray):
        """Fit on historical data"""
        self.threshold = np.percentile(X, self.percentile)
        return self
    
    def predict(self, X: np.ndarray) -> np.ndarray:
        """Predict peaks"""
        if self.threshold is None:
            raise ValueError("Detector not fitted.")
        return X > self.threshold
