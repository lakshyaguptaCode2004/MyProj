"""Feature Engineering Module"""

import pandas as pd
import numpy as np
from typing import List, Tuple

class FeatureEngineer:
    """Engineer features from raw smart grid data"""
    
    def __init__(self, df: pd.DataFrame):
        self.df = df.copy()
    
    def add_cyclical_features(self):
        """Add cyclical time encodings (sine/cosine)"""
        # Hour cyclical encoding
        self.df['hour_sin'] = np.sin(2 * np.pi * self.df['hour'] / 24)
        self.df['hour_cos'] = np.cos(2 * np.pi * self.df['hour'] / 24)

        # Day of week cyclical encoding
        self.df['dow_sin'] = np.sin(2 * np.pi * self.df['day_of_week'] / 7)
        self.df['dow_cos'] = np.cos(2 * np.pi * self.df['day_of_week'] / 7)

        # Month cyclical encoding (using timestamp column)
        if 'timestamp' in self.df.columns:
            self.df['timestamp'] = pd.to_datetime(self.df['timestamp'])
            self.df['month'] = self.df['timestamp'].dt.month
            month = self.df['month']
        else:
            month = 6
        self.df['month_sin'] = np.sin(2 * np.pi * month / 12)
        self.df['month_cos'] = np.cos(2 * np.pi * month / 12)

        return self
    
    def add_rolling_features(self, windows=[4, 24, 96]):
        """Add rolling statistics (4=1hr, 24=6hr, 96=24hr for 15min data)"""
        for w in windows:
            self.df[f'load_roll_mean_{w}'] = (
                self.df['load_kw'].rolling(w, min_periods=1).mean()
            )
            self.df[f'load_roll_std_{w}'] = (
                self.df['load_kw'].rolling(w, min_periods=1).std()
            )
            self.df[f'load_roll_max_{w}'] = (
                self.df['load_kw'].rolling(w, min_periods=1).max()
            )
            self.df[f'load_roll_min_{w}'] = (
                self.df['load_kw'].rolling(w, min_periods=1).min()
            )
        
        return self
    
    def add_lag_features(self, lags=[1, 4, 24, 96]):
        """Add lagged features (1=15min, 4=1hr, 24=6hr, 96=24hr)"""
        for lag in lags:
            self.df[f'load_lag_{lag}'] = self.df['load_kw'].shift(lag)
            self.df[f'price_lag_{lag}'] = self.df['price_per_kwh'].shift(lag)
            self.df[f'temp_lag_{lag}'] = self.df['temperature_c'].shift(lag)
        
        return self
    
    def add_difference_features(self, lags=[1, 24, 96]):
        """Add difference features (momentum indicators)"""
        for lag in lags:
            self.df[f'load_diff_{lag}'] = self.df['load_kw'].diff(lag)
            self.df[f'price_diff_{lag}'] = self.df['price_per_kwh'].diff(lag)
        
        return self
    
    def add_interaction_features(self):
        """Add interaction features"""
        # Temperature-load interaction
        self.df['temp_load_interaction'] = (
            self.df['temperature_c'] * self.df['load_kw']
        )
        
        # Price-renewable interaction
        self.df['price_renewable_interaction'] = (
            self.df['price_per_kwh'] * self.df['renewable_pct']
        )
        
        return self
    
    def handle_missing(self):
        """Fill missing values using forward/backward fill"""
        self.df.fillna(method='ffill', inplace=True)
        self.df.fillna(method='bfill', inplace=True)
        return self
    
    def engineer_all(self):
        """Run all feature engineering"""
        return (self
                .add_cyclical_features()
                .add_rolling_features()
                .add_lag_features()
                .add_difference_features()
                .add_interaction_features()
                .handle_missing())
    
    def get_data(self):
        """Return engineered data"""
        return self.df


class WindowGenerator:
    """Generate sliding windows for sequence modeling"""
    
    def __init__(self, data, input_width, label_width, shift, 
                 label_columns=None):
        self.data = data
        self.input_width = input_width
        self.label_width = label_width
        self.shift = shift
        self.label_columns = label_columns
        
        self.total_window_size = input_width + shift
        
        if label_columns is not None:
            self.label_columns_indices = {
                name: idx for idx, name in enumerate(label_columns)
            }
    
    def __repr__(self):
        return '\n'.join([
            f'Total window size: {self.total_window_size}',
            f'Input indices: {list(range(self.input_width))}',
            f'Label indices: {list(range(self.input_width, self.total_window_size))}',
            f'Label column name(s): {self.label_columns}'
        ])
    
    def split_window(self, features):
        """Split window into inputs and labels"""
        inputs = features[:self.input_width]
        labels = features[self.input_width:]
        
        if self.label_columns is not None:
            labels = np.take(labels, 
                           [self.label_columns_indices.get(name, None) 
                            for name in self.label_columns], axis=-1)
        
        return inputs, labels
    
    def plot(self, model=None, plot_col='load_kw', max_subplots=3):
        """Visualize windows"""
        inputs, labels = self.example
        plt = self._plot(inputs, labels, 'Inputs', plot_col, max_subplots)
        if model is not None:
            predictions = model(inputs)
            self._plot(predictions, labels, 'Predictions', plot_col, max_subplots)

