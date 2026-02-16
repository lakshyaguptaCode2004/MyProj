"""
Synthetic Smart Grid Dataset Generator
Generates realistic 365-day electricity, weather, pricing, and carbon data
"""

import numpy as np
import pandas as pd
import random
import os
from datetime import datetime
from typing import Tuple, List

class SmartGridDataGenerator:
    """Generate realistic synthetic smart grid data"""
    
    def __init__(self, start_date="2023-01-01", num_days=365, freq_min=15, seed=42):
        np.random.seed(seed)
        random.seed(seed)
        
        self.start_date = pd.to_datetime(start_date)
        self.num_days = num_days
        self.freq_min = freq_min
        self.timestamps = pd.date_range(
            start=self.start_date,
            periods=(num_days * 24 * 60) // freq_min,
            freq=f'{freq_min}min'
        )
    
    def generate_load(self) -> np.ndarray:
        """Generate electricity load with realistic patterns"""
        n = len(self.timestamps)
        load = np.zeros(n)
        
        for i, ts in enumerate(self.timestamps):
            base = 500  # Base 500 kW
            hour = ts.hour + ts.minute / 60
            
            # Daily pattern
            if 6 <= hour < 9:  # Morning peak
                daily = 300 * np.sin((hour - 6) * np.pi / 3)
            elif 17 <= hour < 22:  # Evening peak
                daily = 450 * np.sin((hour - 17) * np.pi / 5)
            elif hour >= 22 or hour < 6:  # Night minimum
                daily = -100
            else:
                daily = 100 * np.sin(hour * np.pi / 12)
            
            # Weekly pattern
            weekly = -100 if ts.dayofweek >= 5 else 0
            
            # Seasonal pattern
            seasonal = 200 * abs(np.cos(2 * np.pi * ts.dayofyear / 365))
            
            # Noise
            noise = np.random.normal(0, 30)
            
            # Anomalies (2% chance)
            spike = np.random.uniform(200, 500) if np.random.random() < 0.02 else 0
            
            load[i] = max(base + daily + weekly + seasonal + noise + spike, 100)
        
        return load
    
    def generate_temperature(self) -> np.ndarray:
        """Generate temperature data"""
        n = len(self.timestamps)
        temp = np.zeros(n)
        
        for i, ts in enumerate(self.timestamps):
            # Seasonal average
            avg_temp = 15 + 15 * np.sin(2 * np.pi * (ts.dayofyear - 80) / 365)
            
            # Daily variation
            hour = ts.hour + ts.minute / 60
            daily_var = 5 * np.sin((hour - 6) * np.pi / 12)
            
            noise = np.random.normal(0, 2)
            temp[i] = avg_temp + daily_var + noise
        
        return temp
    
    def generate_pricing(self) -> Tuple[np.ndarray, List[str]]:
        """Generate Time-of-Use pricing"""
        prices = np.zeros(len(self.timestamps))
        tiers = []
        
        for i, ts in enumerate(self.timestamps):
            hour = ts.hour
            
            if 23 <= hour or hour < 7:
                price, tier = 0.08, 'off-peak'
            elif 17 <= hour < 22:
                price, tier = 0.20, 'on-peak'
            else:
                price, tier = 0.12, 'mid-peak'
            
            prices[i] = price + np.random.normal(0, 0.005)
            tiers.append(tier)
        
        return prices, tiers
    
    def generate_carbon(self) -> Tuple[np.ndarray, np.ndarray]:
        """Generate carbon intensity"""
        carbon = np.zeros(len(self.timestamps))
        renewable = np.zeros(len(self.timestamps))
        
        for i, ts in enumerate(self.timestamps):
            hour = ts.hour
            
            if 7 <= hour <= 19:  # Solar during day
                solar_factor = np.sin((hour - 7) * np.pi / 12)
                renew_pct = 20 + 40 * solar_factor
            else:
                renew_pct = 15
            
            carbon_val = 600 * (1 - renew_pct / 100) + np.random.normal(0, 20)
            
            carbon[i] = max(carbon_val, 150)
            renewable[i] = np.clip(renew_pct + np.random.normal(0, 3), 5, 80)
        
        return carbon, renewable
    
    def generate_user_feedback(self, n=10000) -> pd.DataFrame:
        """Generate synthetic user feedback"""
        templates = {
            'comfort': ["Don't adjust {app}", "Keep {app} at current setting"],
            'cost': ["Minimize costs", "Shift {app} to off-peak"],
            'env': ["Use renewable energy", "Minimize carbon"],
            'flex': ["{app} can be delayed", "No strict requirements"]
        }
        
        apps = ['EV', 'HVAC', 'washer', 'dryer', 'pool pump']
        data = []
        
        for _ in range(n):
            cat = random.choice(list(templates.keys()))
            text = random.choice(templates[cat]).format(app=random.choice(apps))
            
            sentiment = {'comfort': 0.3, 'cost': 0.6, 'env': 0.7, 'flex': 0.8}[cat]
            flexibility = {'comfort': 0.2, 'cost': 0.7, 'env': 0.6, 'flex': 0.9}[cat]
            
            data.append({
                'text': text,
                'category': cat,
                'sentiment': sentiment + np.random.normal(0, 0.1),
                'flexibility': flexibility + np.random.normal(0, 0.1)
            })
        
        return pd.DataFrame(data)
    
    def save_all(self, output_dir="./data/synthetic"):
        """Generate and save all datasets"""
        os.makedirs(output_dir, exist_ok=True)
        
        print("📊 Generating Smart Grid Synthetic Dataset...")
        print(f"   Duration: {self.num_days} days, Frequency: {self.freq_min}min")
        print()
        
        print("   ⚡ Generating load patterns...")
        load = self.generate_load()
        
        print("   🌡️  Generating temperature...")
        temp = self.generate_temperature()
        
        print("   💰 Generating pricing tiers...")
        prices, tiers = self.generate_pricing()
        
        print("   🌱 Generating carbon intensity...")
        carbon, renewable = self.generate_carbon()
        
        # Main dataset
        df = pd.DataFrame({
            'timestamp': self.timestamps,
            'load_kw': load,
            'temperature_c': temp,
            'humidity_pct': 70 - 1.5 * (temp - 15) + np.random.normal(0, 5, len(temp)),
            'price_per_kwh': prices,
            'pricing_tier': tiers,
            'carbon_intensity': carbon,
            'renewable_pct': renewable,
            'hour': self.timestamps.hour,
            'day_of_week': self.timestamps.dayofweek,
            'is_weekend': (self.timestamps.dayofweek >= 5).astype(int)
        })
        
        df.to_csv(f"{output_dir}/smart_grid_data.csv", index=False)
        print(f"\n   ✓ Main dataset: {len(df):,} rows")
        print(f"     Period: {df['timestamp'].min()} to {df['timestamp'].max()}")
        print(f"     Load: {df['load_kw'].min():.1f} - {df['load_kw'].max():.1f} kW")
        print(f"     Temperature: {df['temperature_c'].min():.1f} - {df['temperature_c'].max():.1f}°C")
        
        # User feedback
        print("\n   📝 Generating user feedback...")
        feedback = self.generate_user_feedback()
        feedback.to_csv(f"{output_dir}/user_feedback.csv", index=False)
        print(f"   ✓ Feedback: {len(feedback):,} samples")
        print(f"     Categories: {feedback['category'].unique().tolist()}")
        
        print(f"\n✅ All data saved to: {output_dir}")
        
        return df, feedback

if __name__ == "__main__":
    gen = SmartGridDataGenerator(num_days=365, freq_min=15)
    gen.save_all()
