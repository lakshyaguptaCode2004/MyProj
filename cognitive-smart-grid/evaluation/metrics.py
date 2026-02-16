"""Comprehensive Metrics"""

import numpy as np
from typing import Dict

class MetricsCalculator:
    """Calculate all evaluation metrics"""
    
    @staticmethod
    def forecasting_metrics(y_true, y_pred) -> Dict:
        """Forecasting metrics"""
        mae = np.mean(np.abs(y_true - y_pred))
        mse = np.mean((y_true - y_pred) ** 2)
        rmse = np.sqrt(mse)
        mape = np.mean(np.abs((y_true - y_pred) / (y_true + 1e-8))) * 100
        r2 = 1 - (np.sum((y_true - y_pred) ** 2) / np.sum((y_true - np.mean(y_true)) ** 2 + 1e-8))
        
        return {'mae': mae, 'mse': mse, 'rmse': rmse, 'mape': mape, 'r2': r2}
    
    @staticmethod
    def peak_detection_metrics(y_true, y_pred) -> Dict:
        """Peak detection metrics"""
        tp = np.sum((y_pred == 1) & (y_true == 1))
        fp = np.sum((y_pred == 1) & (y_true == 0))
        tn = np.sum((y_pred == 0) & (y_true == 0))
        fn = np.sum((y_pred == 0) & (y_true == 1))
        
        precision = tp / (tp + fp + 1e-8)
        recall = tp / (tp + fn + 1e-8)
        f1 = 2 * (precision * recall) / (precision + recall + 1e-8)
        
        return {'precision': precision, 'recall': recall, 'f1': f1}
    
    @staticmethod
    def demand_response_metrics(baseline_load, optimized_load, prices, carbon) -> Dict:
        """Demand response metrics"""
        peak_reduction = (np.max(baseline_load) - np.max(optimized_load)) / (np.max(baseline_load) + 1e-8) * 100
        cost_savings = (np.sum(baseline_load * prices) - np.sum(optimized_load * prices)) / (np.sum(baseline_load * prices) + 1e-8) * 100
        carbon_reduction = (np.sum(baseline_load * carbon) - np.sum(optimized_load * carbon)) / (np.sum(baseline_load * carbon) + 1e-8) * 100
        
        return {
            'peak_reduction_percent': peak_reduction,
            'cost_savings_percent': cost_savings,
            'carbon_reduction_percent': carbon_reduction
        }
