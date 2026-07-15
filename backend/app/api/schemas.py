from pydantic import BaseModel
from typing import List, Optional

class Spot(BaseModel):
    id: int
    name: str
    lat: float
    lon: float
    habitat: Optional[str] = None

class PredictRequest(BaseModel):
    lat: float
    lon: float

class PredictResponse(BaseModel):
    fish_probability: float
    recommended_species: List[str]

class AlertResponse(BaseModel):
    should_alert: bool
    message: str
