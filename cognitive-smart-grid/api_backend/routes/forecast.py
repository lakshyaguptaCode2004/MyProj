"""API route endpoints"""

from fastapi import APIRouter, HTTPException
import numpy as np

router = APIRouter()

@router.get("/forecast")
async def forecast(hours_ahead: int = 24):
    """Get hourly load forecast"""
    return {
        "forecast": np.random.normal(500, 100, hours_ahead).tolist(),
        "hours_ahead": hours_ahead,
        "confidence": 0.92
    }

@router.get("/peak-risk")
async def peak_risk():
    """Get peak risk probability"""
    return {
        "risk_score": 0.45,
        "is_peak_likely": False,
        "confidence": 0.87
    }

@router.post("/optimize")
async def optimize_demand(consider_carbon: bool = True):
    """Get demand response recommendations"""
    return {
        "recommendations": {
            "hvac": "off",
            "ev_charger": "shift_to_22:00"
        },
        "peak_reduction": 18.3,
        "cost_savings": 2.45
    }
