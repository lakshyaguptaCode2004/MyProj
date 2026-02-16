"""Risk Scoring for Peak Detection"""

import numpy as np
from typing import Dict

class PeakRiskScorer:
    """Ensemble risk scorer combining multiple detection methods"""
    
    def __init__(self, detectors: Dict = None):
        """
        Args:
            detectors: Dictionary of detector names and instances
        """
        self.detectors = detectors or {}
        self.weights = None
    
    def add_detector(self, name: str, detector, weight: float = 1.0):
        """Add a detector"""
        self.detectors[name] = (detector, weight)
    
    def predict_ensemble(self, X: np.ndarray) -> Dict:
        """Get ensemble risk score
        
        Returns:
            Dictionary with individual and ensemble scores
        """
        scores = {}
        weights_sum = 0
        weighted_score = np.zeros(len(X))
        
        for name, (detector, weight) in self.detectors.items():
            if hasattr(detector, 'get_peak_probability'):
                score = detector.get_peak_probability(X)
            elif hasattr(detector, 'score_anomaly'):
                score = detector.score_anomaly(X)
            elif hasattr(detector, 'predict'):
                pred = detector.predict(X)
                score = pred.astype(float)
            else:
                continue
            
            scores[name] = score
            weighted_score += score * weight
            weights_sum += weight
        
        ensemble_score = weighted_score / weights_sum if weights_sum > 0 else weighted_score
        
        return {
            'individual_scores': scores,
            'ensemble_score': ensemble_score,
            'is_peak': ensemble_score > 0.5
        }
    
    def get_confidence(self, X: np.ndarray) -> np.ndarray:
        """Get confidence of peak prediction"""
        result = self.predict_ensemble(X)
        scores_array = np.array(list(result['individual_scores'].values()))
        
        if len(scores_array) == 0:
            return np.zeros(len(X))
        
        # Agreement between detectors
        confidence = 1 - np.std(scores_array, axis=0)
        return np.clip(confidence, 0, 1)
