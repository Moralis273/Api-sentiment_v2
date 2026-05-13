from pydantic import BaseModel

class HealthResponse(BaseModel):
    status: str
    
class HealthInfoResponse(BaseModel):
    project_name: str
    api_version: str
    environment: str
    model_name: str