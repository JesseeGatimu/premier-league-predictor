import pickle
import joblib
import numpy as np
from pathlib import Path
from typing import Dict, Tuple, Optional
import xgboost as xgb
from sklearn.preprocessing import LabelEncoder
from ..core.config import settings

class MatchPredictor:
    def __init__(self):
        self.model = None
        self.encoder = None
        self.scaler = None
        self.load_models()
    
    def load_models(self):
        """Load all trained models"""
        try:
            with open(settings.MODEL_PATH, "rb") as f:
                self.model = pickle.load(f)
            
            with open(settings.ENCODER_PATH, "rb") as f:
                self.encoder = pickle.load(f)
            
            self.scaler = joblib.load(settings.SCALER_PATH)
            print("✅ Models loaded successfully")
        except Exception as e:
            print(f"❌ Error loading models: {e}")
            raise
    
    def predict(self, features: np.ndarray) -> Tuple[str, int, int, Optional[Dict[str, float]]]:
        """
        Predict match outcome
        Returns: (result, home_points, away_points, probabilities)
        """
        # Scale features
        features_scaled = self.scaler.transform(features.reshape(1, -1))
        
        # Get probabilities if model supports it
        probabilities = None
        if hasattr(self.model, "predict_proba"):
            probs = self.model.predict_proba(features_scaled)[0]
            probabilities = {
                "H": float(probs[2]),  # Assuming H=2, D=1, A=0
                "D": float(probs[1]),
                "A": float(probs[0])
            }
        
        # Predict
        prediction = self.model.predict(features_scaled)
        result = self.encoder.inverse_transform(prediction)[0]
        
        # Convert result to points
        if result == 'H':
            home_points, away_points = 3, 0
        elif result == 'A':
            home_points, away_points = 0, 3
        else:
            home_points, away_points = 1, 1
        
        return result, home_points, away_points, probabilities
    
    def get_team_stats(self, team_name: str, stats_df):
        """Get team stats from dataframe"""
        team_stats = stats_df[stats_df["Team"] == team_name].iloc[0]
        return {
            "avg_goals_scored": team_stats["avg_goals_scored"],
            "avg_goals_conceded": team_stats["avg_goals_conceded"],
            "avg_points": team_stats["avg_points"]
        }

# Create a singleton instance
predictor = MatchPredictor()