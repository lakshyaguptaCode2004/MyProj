"""Evaluation metrics for forecasting"""

import numpy as np
from typing import Tuple, Dict
import json

class ForecasterEvaluator:
    """Evaluate forecasting models"""
    
    @staticmethod
    def mae(y_true: np.ndarray, y_pred: np.ndarray) -> float:
        """Mean Absolute Error"""
        return np.mean(np.abs(y_true - y_pred))
    
    @staticmethod
    def mse(y_true: np.ndarray, y_pred: np.ndarray) -> float:
        """Mean Squared Error"""
        return np.mean((y_true - y_pred) ** 2)
    
    @staticmethod
    def rmse(y_true: np.ndarray, y_pred: np.ndarray) -> float:
        """Root Mean Squared Error"""
        return np.sqrt(ForecasterEvaluator.mse(y_true, y_pred))
    
    @staticmethod
    def mape(y_true: np.ndarray, y_pred: np.ndarray) -> float:
        """Mean Absolute Percentage Error"""
        return np.mean(np.abs((y_true - y_pred) / y_true)) * 100
    
    @staticmethod
    def r2(y_true: np.ndarray, y_pred: np.ndarray) -> float:
        """R-squared"""
        ss_res = np.sum((y_true - y_pred) ** 2)
        ss_tot = np.sum((y_true - np.mean(y_true)) ** 2)
        return 1 - (ss_res / ss_tot)
    
    @staticmethod
    def smape(y_true: np.ndarray, y_pred: np.ndarray) -> float:
        """Symmetric Mean Absolute Percentage Error"""
        denominator = (np.abs(y_true) + np.abs(y_pred))
        diff = np.abs(y_true - y_pred) / denominator
        diff[denominator == 0] = 0
        return np.mean(diff) * 100
    
    @staticmethod
    def crps(y_true: np.ndarray, y_pred_dist: np.ndarray) -> float:
        """Continuous Ranked Probability Score (simplified)"""
        # y_pred_dist should be empirical CDF values
        return np.mean(np.abs(y_pred_dist - y_true))
    
    @staticmethod
    def peak_absolute_error(y_true: np.ndarray, y_pred: np.ndarray) -> float:
        """Error during peak hours (top 20% loads)"""
        threshold = np.percentile(y_true, 80)
        peak_mask = y_true >= threshold
        return np.mean(np.abs(y_true[peak_mask] - y_pred[peak_mask]))
    
    @staticmethod
    def evaluate(y_true: np.ndarray, y_pred: np.ndarray,
                 denormalize_fn=None) -> Dict[str, float]:
        """Comprehensive evaluation
        
        Args:
            y_true: Ground truth
            y_pred: Predictions
            denormalize_fn: Function to denormalize (optional)
        
        Returns:
            Dictionary of metrics
        """
        # Denormalize if needed
        if denormalize_fn is not None:
            y_true_denorm = denormalize_fn(y_true)
            y_pred_denorm = denormalize_fn(y_pred)
        else:
            y_true_denorm = y_true
            y_pred_denorm = y_pred
        
        metrics = {
            'mae': ForecasterEvaluator.mae(y_true_denorm, y_pred_denorm),
            'mse': ForecasterEvaluator.mse(y_true_denorm, y_pred_denorm),
            'rmse': ForecasterEvaluator.rmse(y_true_denorm, y_pred_denorm),
            'mape': ForecasterEvaluator.mape(y_true_denorm, y_pred_denorm),
            'smape': ForecasterEvaluator.smape(y_true_denorm, y_pred_denorm),
            'r2': ForecasterEvaluator.r2(y_true_denorm, y_pred_denorm),
            'peak_mae': ForecasterEvaluator.peak_absolute_error(
                y_true_denorm, y_pred_denorm
            )
        }
        
        return metrics
    
    @staticmethod
    def print_metrics(metrics: Dict[str, float], model_name: str = "Model"):
        """Pretty print metrics"""
        print(f"\n{'='*50}")
        print(f"  {model_name} - FORECASTING METRICS")
        print(f"{'='*50}")
        print(f"  MAE (Mean Absolute Error):     {metrics['mae']:>10.2f} kW")
        print(f"  RMSE (Root Mean Squared):      {metrics['rmse']:>10.2f} kW")
        print(f"  MAPE (Mean Absolute %):        {metrics['mape']:>10.2f}%")
        print(f"  SMAPE (Symmetric Mean Abs %):  {metrics['smape']:>10.2f}%")
        print(f"  R² (Coefficient):              {metrics['r2']:>10.4f}")
        print(f"  Peak MAE:                      {metrics['peak_mae']:>10.2f} kW")
        print(f"{'='*50}\n")
    
    @staticmethod
    def save_metrics(metrics: Dict[str, float], path: str):
        """Save metrics to JSON"""
        with open(path, 'w') as f:
            json.dump(metrics, f, indent=2)
