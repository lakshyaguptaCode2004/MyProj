"""Digital Twin for Grid Simulation"""

import numpy as np
from typing import Dict, List

class GridDigitalTwin:
    """Digital twin of smart grid"""
    
    def __init__(self, num_customers=100):
        self.num_customers = num_customers
        self.simulation_time = 0
    
    def simulate_heatwave(self, base_load: np.ndarray,
                         severity=1.5) -> np.ndarray:
        """Simulate heatwave impact
        
        Args:
            base_load: Base load profile
            severity: Multiplier for AC demand
        
        Returns:
            Modified load with heatwave
        """
        heatwave_load = base_load.copy()
        peak_hours = np.where((np.arange(len(base_load)) % 96) > 56)[0]  # 2pm-7pm
        heatwave_load[peak_hours] *= severity
        return heatwave_load
    
    def simulate_outage(self, load: np.ndarray,
                       outage_hours: List[int],
                       affected_fraction=0.2) -> np.ndarray:
        """Simulate partial outage
        
        Args:
            load: Original load
            outage_hours: Hours of outage
            affected_fraction: Fraction of load affected
        
        Returns:
            Modified load
        """
        outage_load = load.copy()
        for hour in outage_hours:
            outage_load[hour] *= (1 - affected_fraction)
        return outage_load
    
    def simulate_renew_variability(self, renewable_pct: np.ndarray,
                                  volatility=0.2) -> np.ndarray:
        """Simulate renewable energy variability"""
        noise = np.random.normal(0, volatility, len(renewable_pct))
        return np.clip(renewable_pct + noise * 100, 0, 100)
    
    def simulate_demand_response(self, load: np.ndarray,
                                response_actions: np.ndarray) -> np.ndarray:
        """Simulate demand response actions
        
        Args:
            load: Original load
            response_actions: Actions (-1 to 1)
        
        Returns:
            Modified load
        """
        # Actions shift/reduce load
        dr_load = load.copy()
        for i, action in enumerate(response_actions):
            if action < 0:  # Reduce load
                dr_load[i] *= (1 + action * 0.3)  # Up to 30% reduction
            elif action > 0:  # Shift load
                shift_amount = action * 0.2 * load[i]
                dr_load[i] -= shift_amount
        
        return np.clip(dr_load, 0, dr_load.max() * 2)
