from fastapi import FastAPI
from app.config import settings

app=FastAPI(
    title=settings.PROJECT_NAME,
    version=settings.API_VERSION,
    description="Production like API for text ML inference"
)

@app.get("/")
def root():
    return {"message": "API is running"}

@app.get("/health")
def health_check():
    return {"status":"ok"}

@app.get("/info")
def info():
    return {"PROJECT_NAME":settings.PROJECT_NAME,
            "API_VERSION":settings.API_VERSION,
            "ENVIRONMENT":settings.ENVIRONMENT
            }
#uvicorn app.main:app --reload