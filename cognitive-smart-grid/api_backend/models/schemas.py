"""Pydantic models for API"""

from pydantic import BaseModel
from typing import List, Dict, Optional

class ForecastRequest(BaseModel):
    hours_ahead: int = 24
    include_uncertainty: bool = True

class ForecastResponse(BaseModel):
    timestamp: str
    load_forecast: List[float]
    uncertainty: Optional[List[float]] = None
    model: str = "ensemble"

class PeakRiskRequest(BaseModel):
    current_state: List[float]

class PeakRiskResponse(BaseModel):
    risk_score: float
    is_peak: bool
    confidence: float
    individual_scores: Dict[str, float]

class NLPAnalysisRequest(BaseModel):
    text: str

class NLPAnalysisResponse(BaseModel):
    sentiment: str
    intent: str
    constraints: Dict[str, bool]
    flexibility_score: float

class DemandResponseRequest(BaseModel):
    forecast_horizon: int = 24
    consider_carbon: bool = True
    user_preferences: Optional[Dict] = None

class DemandResponseResponse(BaseModel):
    recommended_actions: Dict[str, str]
    expected_peak_reduction: float
    expected_cost_savings: float
    expected_carbon_reduction: float

class EvaluationResponse(BaseModel):
    forecasting_mae: float
    forecasting_mape: float
    peak_detection_precision: float
    rl_agent_reward: float
