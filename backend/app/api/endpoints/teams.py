from fastapi import APIRouter, HTTPException
import pandas as pd
from typing import List, Dict, Any
from ...models.schemas import TeamInfo
from ...core.config import settings
from pathlib import Path

router = APIRouter(prefix="/teams", tags=["teams"])

# Load team stats using settings
team_stats_path = settings.DATA_DIR / "team_stats.csv"

if not team_stats_path.exists():
    print(f"⚠️ Warning: team_stats.csv not found at {team_stats_path}")
    print("Please run generate_team_stats.py first")
    team_stats_df = pd.DataFrame()
else:
    team_stats_df = pd.read_csv(team_stats_path)
    print(f"✅ Loaded team stats from {team_stats_path}")

@router.get("/", response_model=List[str])
async def get_all_teams():
    """Get all team names"""
    if team_stats_df.empty:
        raise HTTPException(
            status_code=503,
            detail="Teams not available. Please ensure team_stats.csv exists."
        )
    teams = sorted(team_stats_df["Team"].unique())
    return teams

@router.get("/{team_name}/stats")
async def get_team_stats(team_name: str):
    """Get stats for a specific team"""
    if team_stats_df.empty:
        raise HTTPException(
            status_code=503,
            detail="Team stats not available. Please ensure team_stats.csv exists."
        )
    
    team_stats = team_stats_df[team_stats_df["Team"] == team_name]
    if team_stats.empty:
        raise HTTPException(status_code=404, detail="Team not found")
    
    # Return the latest stats (if there are multiple rows, take the last one)
    return team_stats.iloc[-1].to_dict()