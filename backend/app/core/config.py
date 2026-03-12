from pydantic_settings import BaseSettings
from pathlib import Path

class Settings(BaseSettings):
    APP_NAME: str = "Premier League Predictor"
    APP_VERSION: str = "1.0.0"
    API_PREFIX: str = "/api"
    DEBUG: bool = True
    
    # Paths
    BASE_DIR: Path = Path(__file__).resolve().parent.parent.parent
    MODELS_DIR: Path = BASE_DIR / "models"
    DATA_DIR: Path = BASE_DIR / "data"
    
    # Model files
    MODEL_PATH: Path = MODELS_DIR / "premier_league_xgb_model.pkl"
    ENCODER_PATH: Path = MODELS_DIR / "label_encoder.pkl"
    SCALER_PATH: Path = MODELS_DIR / "scaler.pkl"
    
    class Config:
        env_file = ".env"

settings = Settings()