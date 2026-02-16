"""Utility functions"""

import numpy as np
from datetime import datetime, timedelta
from pathlib import Path
import json

class TimeSeriesUtils:
    """Utilities for time series operations"""
    
    @staticmethod
    def create_sequences(data, seq_length):
        """Create sequences for time series models"""
        X, y = [], []
        for i in range(len(data) - seq_length):
            X.append(data[i:i + seq_length])
            y.append(data[i + seq_length])
        return np.array(X), np.array(y)
    
    @staticmethod
    def create_date_ranges(start, periods, freq='1H'):
        """Create date ranges for time series"""
        import pandas as pd
        return pd.date_range(start=start, periods=periods, freq=freq)

class DataUtils:
    """Data utility functions"""
    
    @staticmethod
    def save_results(results, output_path):
        """Save results to JSON"""
        Path(output_path).parent.mkdir(parents=True, exist_ok=True)
        with open(output_path, 'w') as f:
            json.dump(results, f, indent=2, default=str)
    
    @staticmethod
    def load_results(filepath):
        """Load results from JSON"""
        with open(filepath, 'r') as f:
            return json.load(f)

class LogUtils:
    """Logging utilities"""
    
    @staticmethod
    def get_logger(name, log_file=None):
        """Get configured logger"""
        import logging
        
        logger = logging.getLogger(name)
        logger.setLevel(logging.INFO)
        
        formatter = logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
        )
        
        console_handler = logging.StreamHandler()
        console_handler.setFormatter(formatter)
        logger.addHandler(console_handler)
        
        if log_file:
            file_handler = logging.FileHandler(log_file)
            file_handler.setFormatter(formatter)
            logger.addHandler(file_handler)
        
        return logger
