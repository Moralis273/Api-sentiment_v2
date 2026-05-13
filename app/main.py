from fastapi import FastAPI

app=FastAPI()

@app.get("/")
def root():
    return {"message": "API is running"}


#uvicorn app.main:app --reload