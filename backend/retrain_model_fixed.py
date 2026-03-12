# backend/retrain_model_fixed.py
import pandas as pd
import numpy as np
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.model_selection import train_test_split
import xgboost as xgb
import pickle
import joblib
from pathlib import Path

print("Current versions:")
print(f"pandas: {pd.__version__}")
print(f"numpy: {np.__version__}")
print(f"scikit-learn: {joblib.__version__}")
print(f"xgboost: {xgb.__version__}")

# Load your data
files = [
    'data/EPL_2016_2017.csv',
    'data/EPL_2017_2018.csv',
    'data/EPL_2018_2019.csv',
    'data/EPL_2019_2020.csv',
    'data/EPL_2020_2021.csv',
    'data/EPL_2021_2022.csv',
    'data/EPL_2022_2023.csv',
    'data/EPL_2023_2024.csv',
]

dfs = []
for file in files:
    try:
        df = pd.read_csv(file)
        dfs.append(df)
        print(f"✅ Loaded {file}")
    except FileNotFoundError:
        print(f"⚠️ File not found: {file}")

if not dfs:
    print("❌ No data files found!")
    exit(1)

# Combine data
epl_data = pd.concat(dfs, ignore_index=True)
print(f"✅ Total rows: {len(epl_data)}")

# Keep relevant columns
columns_to_keep = [
    'Date', 'HomeTeam', 'AwayTeam', 'FTHG', 'FTAG', 'FTR'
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

# Create home and away dataframes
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

team_matches = team_matches.dropna()

# Get latest stats
latest_stats = team_matches.groupby('Team').last().reset_index()

# Merge with original data
home_stats = latest_stats[['Team', 'avg_goalsscored', 'avg_goalsconceded', 'avg_points']].copy()
home_stats.columns = ['HomeTeam', 'home_attack_strength', 'home_defense_strength', 'home_form']

away_stats = latest_stats[['Team', 'avg_goalsscored', 'avg_goalsconceded', 'avg_points']].copy()
away_stats.columns = ['AwayTeam', 'away_attack_strength', 'away_defense_strength', 'away_form']

# Create final dataset
final_dataset = epl_clean.merge(home_stats, on='HomeTeam', how='left')
final_dataset = final_dataset.merge(away_stats, on='AwayTeam', how='left')
final_dataset = final_dataset.dropna()

# Prepare features
features = [
    'home_attack_strength',
    'home_defense_strength',
    'home_form',
    'away_attack_strength',
    'away_defense_strength',
    'away_form'
]

X = final_dataset[features]
y = final_dataset['FTR']

# Encode target
encoder = LabelEncoder()
y_encoded = encoder.fit_transform(y)
print(f"Classes: {encoder.classes_}")

# Split data
X_train, X_test, y_train, y_test = train_test_split(
    X, y_encoded, test_size=0.2, random_state=42
)

# Scale features
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

# Train model
print("Training XGBoost model...")
model = xgb.XGBClassifier(
    n_estimators=700,
    learning_rate=0.01,
    max_depth=5,
    random_state=42,
    eval_metric='mlogloss'
)
model.fit(X_train_scaled, y_train)

# Evaluate
accuracy = model.score(X_test_scaled, y_test)
print(f"✅ Model accuracy: {accuracy:.3f}")

# Save models
models_dir = Path("models")
models_dir.mkdir(exist_ok=True)

with open(models_dir / "premier_league_xgb_model.pkl", "wb") as f:
    pickle.dump(model, f)

with open(models_dir / "label_encoder.pkl", "wb") as f:
    pickle.dump(encoder, f)

joblib.dump(scaler, models_dir / "scaler.pkl")

print("✅ Models saved successfully!")

# Also save team stats
team_stats = latest_stats[['Team', 'avg_goalsscored', 'avg_goalsconceded', 'avg_points']].copy()
team_stats.columns = ['Team', 'avg_goals_scored', 'avg_goals_conceded', 'avg_points']
team_stats.to_csv('data/team_stats.csv', index=False)
print("✅ Team stats saved to data/team_stats.csv")