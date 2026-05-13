from fastapi import APIRouter
from app.config import settings
from app.schemas.health import HealthResponse,HealthInfoResponse

router=APIRouter(
    prefix="/health",
    tags=["Health"]
)

@router.get("",
            response_model=HealthResponse)
def health_check():
    return {"status":"ok"}

@router.get("/info",
            response_model=HealthInfoResponse)
def info():
    return {
        "project_name": settings.PROJECT_NAME,
        "api_version": settings.API_VERSION,
        "environment": settings.ENVIRONMENT,
        "model_name": settings.MODEL_NAME,
            }