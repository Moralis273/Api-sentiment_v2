from sqlalchemy.orm import Session
from app.models.prediction import Prediction
from sqlalchemy.orm import query

def create_prediction(
            db: Session,
            prediction_data: dict
                                    ) -> Prediction:
    prediction=Prediction(
        request_id=prediction_data["request_id"],
        text=prediction_data["text"],
        label=prediction_data["label"],
        score=prediction_data["score"],
        processing_time=prediction_data["processing_time"],
        model_name=prediction_data["model_name"],
        model_version=prediction_data["model_version"]
    )
    db.add(prediction)
    db.commit()
    db.refresh(prediction)
    return prediction

def get_recent_predictions(db: Session, limit: int=10) -> list[Prediction]:
    return db.query(Prediction).order_by(Prediction.created_at.desc()).limit(limit).all()
