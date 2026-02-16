"""Data Loader Module"""

import pandas as pd
import numpy as np
from pathlib import Path
from typing import Tuple, Dict

class DataLoader:
    """Load and validate datasets"""
    
    def __init__(self, data_path: str):
        self.data_path = Path(data_path)
    
    def load_csv(self, filename: str, **kwargs) -> pd.DataFrame:
        """Load CSV file"""
        filepath = self.data_path / filename
        if not filepath.exists():
            raise FileNotFoundError(f"File not found: {filepath}")
        
        df = pd.read_csv(filepath, **kwargs)
        print(f"✓ Loaded {filename}: {df.shape[0]:,} rows, {df.shape[1]} columns")
        return df
    
    def load_smart_grid_data(self) -> pd.DataFrame:
        """Load smart grid data"""
        df = self.load_csv('smart_grid_data.csv')
        df['timestamp'] = pd.to_datetime(df['timestamp'])
        return df
    
    def load_user_feedback(self) -> pd.DataFrame:
        """Load user feedback"""
        return self.load_csv('user_feedback.csv')
    
    def load_npy(self, filename: str) -> np.ndarray:
        """Load numpy array"""
        filepath = self.data_path / filename
        if not filepath.exists():
            raise FileNotFoundError(f"File not found: {filepath}")
        
        data = np.load(filepath)
        print(f"✓ Loaded {filename}: shape {data.shape}")
        return data
    
    def validate_temporal_data(self, df: pd.DataFrame, 
                              timestamp_col: str = 'timestamp') -> bool:
        """Validate temporal data"""
        assert timestamp_col in df.columns, f"{timestamp_col} not found"
        assert pd.api.types.is_datetime64_any_dtype(df[timestamp_col]), \
            f"{timestamp_col} is not datetime"
        
        # Check for gaps
        ts = df[timestamp_col]
        gaps = ts.diff().mode()[0]
        print(f"✓ Sampling frequency: {gaps}")
        
        return True
    
    def validate_numeric_data(self, df: pd.DataFrame, 
                             columns: list = None) -> bool:
        """Validate numeric data"""
        if columns is None:
            columns = df.select_dtypes(include=[np.number]).columns
        
        for col in columns:
            assert not df[col].isna().all(), f"{col} is all NaN"
            assert df[col].dtype in [np.float32, np.float64, np.int32, np.int64], \
                f"{col} is not numeric"
        
        print(f"✓ All {len(columns)} numeric columns validated")
        return True

