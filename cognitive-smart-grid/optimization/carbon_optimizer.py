"""Carbon-Aware Optimization"""

import numpy as np
from typing import Dict, List

class CarbonAwareOptimizer:
    """Optimize appliance scheduling based on carbon intensity"""
    
    def __init__(self):
        self.carbon_history = []
        self.renewable_forecast = []
    
    def optimize_schedule(self, appliances: Dict, carbon_intensity: np.ndarray,
                         renewable_pct: np.ndarray, hours_ahead=24) -> Dict:
        """Optimize appliance schedule for low carbon
        
        Args:
            appliances: Dict of appliance requirements
            carbon_intensity: Hourly carbon intensity (kg CO2/kWh)
            renewable_pct: Hourly renewable percentage
            hours_ahead: Forecast horizon
        
        Returns:
            Optimized schedule for each appliance
        """
        schedule = {}
        
        # Find hours with lowest carbon intensity
        low_carbon_hours = np.argsort(carbon_intensity[:hours_ahead])[:len(appliances)]
        
        for i, (appliance_name, details) in enumerate(appliances.items()):
            if i < len(low_carbon_hours):
                scheduled_hour = low_carbon_hours[i]
                schedule[appliance_name] = {
                    'scheduled_hour': scheduled_hour,
                    'carbon_intensity': carbon_intensity[scheduled_hour],
                    'renewable_pct': renewable_pct[scheduled_hour],
                    'reason': 'Low carbon intensity hour'
                }
            else:
                schedule[appliance_name] = {
                    'scheduled_hour': None,
                    'reason': 'Could not find suitable low-carbon window'
                }
        
        return schedule
    
    def estimate_carbon_savings(self, baseline_schedule: np.ndarray,
                               optimized_schedule: np.ndarray,
                               carbon_intensity: np.ndarray) -> Dict:
        """Estimate carbon emission savings
        
        Args:
            baseline_schedule: Baseline load schedule
            optimized_schedule: Optimized load schedule
            carbon_intensity: Hourly carbon intensity
        
        Returns:
            Savings estimate
        """
        baseline_emissions = np.sum(baseline_schedule * carbon_intensity)
        optimized_emissions = np.sum(optimized_schedule * carbon_intensity)
        
        emission_reduction = baseline_emissions - optimized_emissions
        percent_reduction = (emission_reduction / baseline_emissions * 100) if baseline_emissions > 0 else 0
        
        return {
            'baseline_emissions_kg': float(baseline_emissions),
            'optimized_emissions_kg': float(optimized_emissions),
            'emission_reduction_kg': float(emission_reduction),
            'percent_reduction': float(percent_reduction)
        }


class CostOptimizer:
    """Optimize for minimum electricity cost"""
    
    def optimize_schedule(self, appliances: Dict, prices: np.ndarray,
                         hours_ahead=24) -> Dict:
        """Optimize appliance schedule for minimum cost
        
        Args:
            appliances: Dict of appliance requirements
            prices: Hourly electricity prices ($/kWh)
            hours_ahead: Forecast horizon
        
        Returns:
            Optimized schedule
        """
        schedule = {}
        
        # Find cheapest hours
        cheap_hours = np.argsort(prices[:hours_ahead])[:len(appliances)]
        
        for i, (appliance_name, details) in enumerate(appliances.items()):
            if i < len(cheap_hours):
                scheduled_hour = cheap_hours[i]
                schedule[appliance_name] = {
                    'scheduled_hour': scheduled_hour,
                    'price': prices[scheduled_hour],
                    'reason': 'Off-peak hour'
                }
        
        return schedule
    
    def estimate_cost_savings(self, baseline_load: np.ndarray,
                             optimized_load: np.ndarray,
                             prices: np.ndarray) -> Dict:
        """Estimate cost savings"""
        baseline_cost = np.sum(baseline_load * prices)
        optimized_cost = np.sum(optimized_load * prices)
        
        cost_savings = baseline_cost - optimized_cost
        percent_savings = (cost_savings / baseline_cost * 100) if baseline_cost > 0 else 0
        
        return {
            'baseline_cost_dollars': float(baseline_cost),
            'optimized_cost_dollars': float(optimized_cost),
            'cost_savings_dollars': float(cost_savings),
            'percent_savings': float(percent_savings)
        }


class MultiObjectiveOptimizer:
    """Multi- objective optimization (Pareto)"""
    
    def __init__(self, weights=None):
        """
        Args:
            weights: {'cost': 0.3, 'carbon': 0.3, 'peak': 0.4}
        """
        self.weights = weights or {'cost': 0.3, 'carbon': 0.3, 'peak': 0.4}
    
    def optimize(self, load_schedule: np.ndarray,
                prices: np.ndarray,
                carbon: np.ndarray) -> Dict:
        """Multi-objective optimization"""
        
        # Normalize objectives
        cost_norm = (np.sum(load_schedule * prices) / (np.sum(load_schedule) + 1e-8))
        carbon_norm = (np.sum(load_schedule * carbon) / (np.sum(load_schedule) + 1e-8))
        peak_norm = np.max(load_schedule)
        
        # Weighted sum
        composite_score = (
            self.weights['cost'] * cost_norm +
            self.weights['carbon'] * carbon_norm +
            self.weights['peak'] * peak_norm
        )
        
        return {
            'composite_score': float(composite_score),
            'cost_component': float(cost_norm),
            'carbon_component': float(carbon_norm),
            'peak_component': float(peak_norm),
            'weights': self.weights
        }
