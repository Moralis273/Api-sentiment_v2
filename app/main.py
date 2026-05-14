from fastapi import FastAPI
from app.config import settings
from app.api.health import router as health_router
from app.api.prediction import router as prediction_router


app=FastAPI(
    title=settings.PROJECT_NAME,
    version=settings.API_VERSION,
    description="Production like API for text ML inference"
)

@app.get("/")
def root():
    return {"message": "API is running"}

app.include_router(health_router)
app.include_router(prediction_router)


#uvicorn app.main:app --reload