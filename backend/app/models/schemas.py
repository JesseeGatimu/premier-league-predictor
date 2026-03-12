from pydantic import BaseModel, Field
from typing import List, Optional, Dict, Any
from datetime import datetime

class MatchFeatures(BaseModel):
    home_attack_strength: float = Field(..., gt=0, description="Home team attack strength")
    home_defense_strength: float = Field(..., gt=0, description="Home team defense strength")
    home_form: float = Field(..., gt=0, description="Home team form")
    away_attack_strength: float = Field(..., gt=0, description="Away team attack strength")
    away_defense_strength: float = Field(..., gt=0, description="Away team defense strength")
    away_form: float = Field(..., gt=0, description="Away team form")
    
    class Config:
        json_schema_extra = {
            "example": {
                "home_attack_strength": 1.7,
                "home_defense_strength": 1.1,
                "home_form": 1.8,
                "away_attack_strength": 1.3,
                "away_defense_strength": 1.4,
                "away_form": 1.2
            }
        }

class PredictionResponse(BaseModel):
    result: str
    result_full: str
    home_points: int
    away_points: int
    probability: Optional[Dict[str, float]] = None

class TeamStats(BaseModel):
    team: str
    played: int = 0
    wins: int = 0
    draws: int = 0
    losses: int = 0
    goals_for: int = 0
    goals_against: int = 0
    goal_diff: int = 0
    points: int = 0

class SeasonSimulationResponse(BaseModel):
    table: List[TeamStats]
    fixtures: Optional[List[Dict[str, Any]]] = None
    simulation_date: str = Field(default_factory=lambda: datetime.now().isoformat())

class TeamInfo(BaseModel):
    name: str
    stats: Optional[Dict[str, float]] = None

class TeamMatchPrediction(BaseModel):
    home_team: str
    away_team: str