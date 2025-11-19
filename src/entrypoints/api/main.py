from fastapi import FastAPI
from src.entrypoints.api.routers import router

app = FastAPI(
    title="ML Serving API",
    description="DDD-based FastAPI application for serving ML models",
    version="1.0.0",
)

app.include_router(router, prefix="/api/v1", tags=["Prediction"])


@app.get("/health")
def health_check():
    return {"status": "ok"}
