import pandas as pd
from pathlib import Path
from ..core.config import settings

def get_current_teams():
    """Return list of teams from the most recent season in the data."""
    data_dir = settings.DATA_DIR
    # Find the most recent season file (assuming naming pattern EPL_YYYY_YYYY.csv)
    season_files = list(data_dir.glob("EPL_*.csv"))
    if not season_files:
        # Fallback to a hardcoded list of current Premier League teams 2024-25
        return [
            "Arsenal", "Aston Villa", "Bournemouth", "Brentford", "Brighton",
            "Chelsea", "Crystal Palace", "Everton", "Fulham", "Ipswich",
            "Leicester", "Liverpool", "Man City", "Man United", "Newcastle",
            "Nott'm Forest", "Southampton", "Tottenham", "West Ham", "Wolves"
        ]
    # Get the most recent season file (by year)
    latest_file = max(season_files, key=lambda f: int(str(f).split('_')[-2]))
    df = pd.read_csv(latest_file)
    teams = pd.unique(df[['HomeTeam', 'AwayTeam']].values.ravel())
    return sorted(teams.tolist())