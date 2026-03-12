import pandas as pd
import numpy as np
from pathlib import Path

# Create data directory if it doesn't exist
data_dir = Path("data")
data_dir.mkdir(exist_ok=True)

# Load your EPL data files
files = [
    'data/EPL_2016_2017.csv',
    'data/EPL_2017_2018.csv',
    'data/EPL_2018_2019.csv',
    'data/EPL_2019_2020.csv',
    'data/EPL_2020_2021.csv',
    'data/EPL_2021_2022.csv',
    'data/EPL_2022_2023.csv',
    'data/EPL_2023_2024.csv',
    'data/EPL_2024_2025.csv',
]

dfs = []
for file in files:
    file_path = Path(file)
    if file_path.exists():
        df = pd.read_csv(file_path)
        dfs.append(df)
        print(f"✅ Loaded {file}")
    else:
        print(f"⚠️ File not found: {file}")

if not dfs:
    print("❌ No data files found! Please add your CSV files to the data folder.")
    exit(1)

# Combine all data
epl_data = pd.concat(dfs, ignore_index=True)
print(f"✅ Combined {len(epl_data)} rows of data")

# Keep relevant columns
columns_to_keep = [
    'Date', 'HomeTeam', 'AwayTeam', 'FTHG', 'FTAG', 'FTR',
    'HS', 'AS', 'HST', 'AST', 'HC', 'AC', 'HF', 'AF', 'HY', 'AY', 'HR', 'AR'
]
epl_clean = epl_data[columns_to_keep].copy()

# Clean data
epl_clean['Date'] = pd.to_datetime(epl_clean['Date'])
epl_clean = epl_clean.sort_values('Date').reset_index(drop=True)
epl_clean = epl_clean.dropna()

# Create points columns
epl_clean['home_points'] = np.where(epl_clean['FTR'] == 'H', 3,
                                    np.where(epl_clean['FTR'] == 'D', 1, 0))
epl_clean['away_points'] = np.where(epl_clean['FTR'] == 'A', 3,
                                    np.where(epl_clean['FTR'] == 'D', 1, 0))

# Create home and away dataframes for rolling averages
home_df = pd.DataFrame({
    'Date': epl_clean['Date'],
    'Team': epl_clean['HomeTeam'],
    'GoalsScored': epl_clean['FTHG'],
    'GoalsConceded': epl_clean['FTAG'],
    'Points': epl_clean['home_points']
})

away_df = pd.DataFrame({
    'Date': epl_clean['Date'],
    'Team': epl_clean['AwayTeam'],
    'GoalsScored': epl_clean['FTAG'],
    'GoalsConceded': epl_clean['FTHG'],
    'Points': epl_clean['away_points']
})

# Combine all team matches
team_matches = pd.concat([home_df, away_df], ignore_index=True)
team_matches = team_matches.sort_values('Date').reset_index(drop=True)

# Calculate rolling averages
print("Calculating rolling averages...")
for stat in ['GoalsScored', 'GoalsConceded', 'Points']:
    team_matches[f'avg_{stat.lower()}'] = (
        team_matches.groupby('Team')[stat]
        .expanding()
        .mean()
        .shift()
        .reset_index(level=0, drop=True)
    )

# Drop NaN values
team_matches = team_matches.dropna()

# Get the latest stats for each team
latest_stats = team_matches.groupby('Team').last().reset_index()

# Select and rename columns for team_stats.csv
team_stats = latest_stats[['Team', 'avg_goalsscored', 'avg_goalsconceded', 'avg_points']].copy()
team_stats.columns = ['Team', 'avg_goals_scored', 'avg_goals_conceded', 'avg_points']

# Save to CSV
output_file = data_dir / "team_stats.csv"
team_stats.to_csv(output_file, index=False)
print(f"✅ Team stats saved to {output_file}")
print(f"📊 Found {len(team_stats)} teams:")
print(team_stats['Team'].tolist())

# Also save the full team_matches for reference
team_matches.to_csv(data_dir / "team_matches_full.csv", index=False)
print(f"✅ Full team matches saved to {data_dir / 'team_matches_full.csv'}")