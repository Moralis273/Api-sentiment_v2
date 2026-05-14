from transformers import pipeline
from app.config import settings
import time
import uuid 
import logging
from app.core.logging import get_logger


logger=get_logger(__name__)

class InferenceService:
    def __init__(self):
        self.model_name=settings.MODEL_NAME
        logger.info(f"Loading model: {self.model_name}")
        self.pipeline=pipeline(task="sentiment-analysis",
                               model=self.model_name)
        logger.info("Model loaded successfully")
        
    def predict(self,text: str):
        request_id=str(uuid.uuid4())
        start_time=time.time()
        logger.info(f"[{request_id}] Prediction started")
        
        prediction=self.pipeline(text)[0]
        
        label=prediction["label"]
        score=prediction["score"]
        
        if score<settings.NEUTRAL_THRESHOLD:
            label="neutral"
 
            
        end_time=time.time()
        processing_time=(end_time-start_time)*1000
        
        logger.info(f"[{request_id}] Prediction completed: " 
                    f"label ={label}, score ={score:.4f}, " 
                    f"latency_ms={processing_time:.2f}"
                    )
        return {
                "request_id": request_id,
                "text":text,
                "label":label,
                "score":score,
                "processing_time":round(processing_time,2),
                "model_name":self.model_name,
                "model_version": settings.MODEL_VERSION,}