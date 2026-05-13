from pydantic import BaseModel

class PredictRequest(BaseModel):
    text: str

class PredictResponse(BaseModel):
    request_id: str
    text: str
    label: str
    score: float
    processing_time: float