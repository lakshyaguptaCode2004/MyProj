"""Complete Preprocessing Pipeline"""

import pandas as pd
import numpy as np
from pathlib import Path
import joblib
import json

from .data_loader import DataLoader
from .feature_engineering import FeatureEngineer
from .normalization import Normalizer, TargetNormalizer

class PreprocessingPipeline:
    """Complete data preprocessing pipeline"""
    
    def __init__(self, data_path: str = "./data/synthetic"):
        self.data_path = data_path
        self.loader = DataLoader(data_path)
        self.feature_scaler = Normalizer('standard')
        self.target_scaler = TargetNormalizer('standard')
        self.feature_cols = None
        self.metadata = {}
    
    def load_data(self) -> pd.DataFrame:
        """Load raw data"""
        print("\n📊 Loading raw data...")
        df = self.loader.load_smart_grid_data()
        self.loader.validate_temporal_data(df, 'timestamp')
        return df
    
    def engineer_features(self, df: pd.DataFrame) -> pd.DataFrame:
        """Engineer features"""
        print("\n🔨 Engineering features...")
        engineer = FeatureEngineer(df)
        df_eng = engineer.engineer_all().get_data()
        print(f"   Total features: {df_eng.shape[1]}")
        return df_eng
    
    def split_data(self, df: pd.DataFrame, 
                   train_ratio: float = 0.7, 
                   val_ratio: float = 0.15) -> dict:
        """Split into train/val/test"""
        print("\n✂️  Splitting data...")
        n = len(df)
        train_end = int(n * train_ratio)
        val_end = int(n * (train_ratio + val_ratio))
        
        splits = {
            'train': df.iloc[:train_end],
            'val': df.iloc[train_end:val_end],
            'test': df.iloc[val_end:]
        }
        
        for split_name, split_df in splits.items():
            print(f"   {split_name}: {len(split_df):,} samples "
                  f"({len(split_df)/n*100:.1f}%)")
        
        return splits
    
    def prepare_features(self, splits: dict) -> dict:
        """Normalize features"""
        print("\n📈 Normalizing features...")
        
        # Get feature columns
        exclude_cols = ['timestamp', 'load_kw', 'pricing_tier']
        self.feature_cols = [
            c for c in splits['train'].columns 
            if c not in exclude_cols
        ]
        
        print(f"   Feature columns: {len(self.feature_cols)}")
        
        # Fit scaler on training data
        X_train_raw = splits['train'][self.feature_cols].values
        self.feature_scaler.fit(X_train_raw)
        
        # Transform all splits
        normalized = {}
        for split_name, split_df in splits.items():
            X = split_df[self.feature_cols].values
            normalized[f'X_{split_name}'] = self.feature_scaler.transform(X)
        
        return normalized
    
    def prepare_targets(self, splits: dict) -> dict:
        """Normalize targets"""
        print("\n🎯 Preparing targets...")
        
        # Fit on training target
        y_train = splits['train']['load_kw'].values
        self.target_scaler.fit(y_train)
        
        # Transform all splits
        targets = {}
        for split_name, split_df in splits.items():
            y = split_df['load_kw'].values
            targets[f'y_{split_name}'] = self.target_scaler.transform(y)
        
        return targets
    
    def save_processed_data(self, data: dict, output_dir: str):
        """Save processed data"""
        Path(output_dir).mkdir(parents=True, exist_ok=True)
        
        print(f"\n💾 Saving processed data to {output_dir}...")
        
        # Save arrays
        for key, array in data.items():
            filepath = Path(output_dir) / f"{key}.npy"
            np.save(filepath, array)
        
        # Save scalers
        self.feature_scaler.save(f"{output_dir}/feature_scaler.pkl")
        self.target_scaler.save(f"{output_dir}/target_scaler.pkl")
        
        # Save metadata
        self.metadata = {
            'feature_columns': self.feature_cols,
            'num_features': len(self.feature_cols),
            'feature_statistics': {
                'mean': float(np.mean(data['X_train'])),
                'std': float(np.std(data['X_train'])),
                'min': float(np.min(data['X_train'])),
                'max': float(np.max(data['X_train']))
            },
            'target_statistics': {
                'mean': float(np.mean(data['y_train'])),
                'std': float(np.std(data['y_train'])),
                'min': float(np.min(data['y_train'])),
                'max': float(np.max(data['y_train']))
            }
        }
        
        with open(f"{output_dir}/metadata.json", 'w') as f:
            json.dump(self.metadata, f, indent=2)
        
        print(f"   ✓ Saved {len(data)} arrays")
        print(f"   ✓ Saved scalers")
        print(f"   ✓ Saved metadata")
    
    def run(self, output_dir: str = "./data/processed") -> dict:
        """Run complete pipeline"""
        print("=" * 60)
        print("  SMART GRID DATA PREPROCESSING PIPELINE")
        print("=" * 60)
        
        # Load
        df = self.load_data()
        
        # Engineer features
        df_eng = self.engineer_features(df)
        
        # Split
        splits = self.split_data(df_eng)
        
        # Prepare features and targets
        X_data = self.prepare_features(splits)
        y_data = self.prepare_targets(splits)
        
        # Combine
        all_data = {**X_data, **y_data}
        
        # Save
        self.save_processed_data(all_data, output_dir)
        
        print("\n" + "=" * 60)
        print("  ✅ PREPROCESSING COMPLETE")
        print("=" * 60)
        
        return all_data

if __name__ == "__main__":
    pipeline = PreprocessingPipeline()
    data = pipeline.run()
