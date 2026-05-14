from fastapi import APIRouter,HTTPException,Depends,Query
from app.schemas.prediction import PredictRequest,PredictResponse,PredictionHistoryItem
from app.services.inference import InferenceService
from app.core.logging import get_logger
from app.repositories.predictions import create_prediction,get_recent_predictions
from sqlalchemy.orm import Session
from app.database import get_db


logger=get_logger(__name__)

router=APIRouter(
    prefix="/predict",
    tags=["Prediction"]
    )
inference_service=InferenceService()

@router.post("/predict",
             response_model=PredictResponse)

def predict(request: PredictRequest,db: Session=Depends(get_db)):
    try:
        result=inference_service.predict(text=request.text)
        create_prediction(db=db,prediction_data=result)
        return result
    except Exception as error:
        logger.exception(f"Prediction failed: {error}")
        raise HTTPException(
            status_code=500,
            detail="Prediction failed"
        )
        
@router.get("/predictions",response_model=list[PredictionHistoryItem])
def get_prediction(limit: int=Query(10,ge=1,le=100),
                   db: Session=Depends(get_db)):
    return get_recent_predictions(db=db,limit=limit)