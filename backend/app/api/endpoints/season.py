from fastapi import APIRouter, HTTPException
import pandas as pd
from typing import List
from ...models.schemas import SeasonSimulationResponse, TeamStats
from ...services.season_simulator import SeasonSimulator
from ...services.team_utils import get_current_teams
from ...core.config import settings
from pathlib import Path

router = APIRouter(prefix="/season", tags=["season"])

# Load team stats
team_stats_path = settings.DATA_DIR / "team_stats.csv"
if team_stats_path.exists():
    team_stats_df = pd.read_csv(team_stats_path)
    # Get latest stats per team
    team_stats_df = team_stats_df.groupby('Team').last().reset_index()
else:
    team_stats_df = pd.DataFrame()

# Get current teams (20 teams)
current_teams = get_current_teams()
# Filter team_stats_df to only current teams
if not team_stats_df.empty:
    team_stats_df = team_stats_df[team_stats_df['Team'].isin(current_teams)]

@router.post("/simulate", response_model=SeasonSimulationResponse)
async def simulate_season():
    """Simulate the current Premier League season (20 teams)"""
    try:
        if team_stats_df.empty:
            raise HTTPException(
                status_code=503, 
                detail="Team stats not available."
            )
        
        simulator = SeasonSimulator(current_teams)
        table = simulator.simulate(team_stats_df)
        
        return SeasonSimulationResponse(
            table=table,
            fixtures=None
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/teams", response_model=List[str])
async def get_teams():
    """Get list of current Premier League teams"""
    return current_teams