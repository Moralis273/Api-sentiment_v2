from fastapi import APIRouter,HTTPException
from app.schemas.prediction import PredictRequest,PredictResponse
from app.services.inference import InferenceService
from app.core.logging import get_logger

logger=get_logger(__name__)

router=APIRouter(
    prefix="/predict",
    tags=["Prediction"]
    )
inference_service=InferenceService()

@router.post("",
             response_model=PredictResponse)

def predict(request: PredictRequest):
    try:
        result=inference_service.predict(text=request.text)
        return result
    except Exception as error:
        logger.exception(f"Prediction failed: {error}")
        raise HTTPException(
            status_code=500,
            detail="Prediction failed"
        )