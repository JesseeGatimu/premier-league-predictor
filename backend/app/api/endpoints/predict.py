from fastapi import APIRouter, HTTPException
import numpy as np
import pandas as pd
from ...models.schemas import MatchFeatures, PredictionResponse, TeamMatchPrediction
from ...services.predictor import predictor
from ...core.config import settings

router = APIRouter(prefix="/predict", tags=["prediction"])

# Load team stats for lookup
team_stats_path = settings.DATA_DIR / "team_stats.csv"
if team_stats_path.exists():
    team_stats_df = pd.read_csv(team_stats_path)
    # Ensure we have the latest stats per team (if multiple rows, take last)
    team_stats_df = team_stats_df.groupby('Team').last().reset_index()
else:
    team_stats_df = None
    print("⚠️ team_stats.csv not found, /predict/match-by-teams will not work.")

@router.post("/match", response_model=PredictionResponse)
async def predict_match(features: MatchFeatures):
    """Predict a single match outcome from feature values"""
    # ... existing code ...

@router.post("/match-by-teams", response_model=PredictionResponse)
async def predict_match_by_teams(payload: TeamMatchPrediction):
    """Predict match outcome given home and away team names"""
    if team_stats_df is None:
        raise HTTPException(status_code=503, detail="Team stats not available")
    
    # Look up home team stats
    home_row = team_stats_df[team_stats_df['Team'] == payload.home_team]
    if home_row.empty:
        raise HTTPException(status_code=404, detail=f"Home team '{payload.home_team}' not found")
    home_stats = home_row.iloc[0]
    
    # Look up away team stats
    away_row = team_stats_df[team_stats_df['Team'] == payload.away_team]
    if away_row.empty:
        raise HTTPException(status_code=404, detail=f"Away team '{payload.away_team}' not found")
    away_stats = away_row.iloc[0]
    
    # Build feature array (order must match training)
    features = np.array([[
        home_stats['avg_goals_scored'],
        home_stats['avg_goals_conceded'],
        home_stats['avg_points'],
        away_stats['avg_goals_scored'],
        away_stats['avg_goals_conceded'],
        away_stats['avg_points']
    ]])
    
    # Get prediction
    result, home_points, away_points, probabilities = predictor.predict(features)
    
    return PredictionResponse(
        result=result,
        result_full={'H': 'Home Win', 'D': 'Draw', 'A': 'Away Win'}.get(result, result),
        home_points=home_points,
        away_points=away_points,
        probability=probabilities
    )