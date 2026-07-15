import os
from pydantic import BaseSettings

class Settings(BaseSettings):
    OPENWEATHER_API_KEY: str 
    ML_MODEL_PATH: str = 'app/models/model.xgb'
    ALERT_CHECK_INTERVAL: int = 1800
    MONITORED_SPOTS_CSV: str = 'app/data/sample_spots.csv'
    class Config:
        env_file = '.env'

settings = Settings()
