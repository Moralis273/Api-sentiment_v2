from pydantic import BaseModel
from datetime import datetime


class PredictRequest(BaseModel):
    text: str

class PredictResponse(BaseModel):
    request_id: str
    text: str
    label: str
    score: float
    processing_time: float
    model_name: str
    model_version: str
    
class PredictionHistoryItem(BaseModel):
    id: int
    request_id: str
    text: str
    label: str
    score: float
    processing_time: float
    model_name: str
    created_at: datetime
    model_version: str
    model_config={"from_attributes": True}