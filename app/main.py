from fastapi import FastAPI

from routes.fact_check import router


app = FastAPI(
    title="Fake News Detector API",
    version="1.0.0"
)

app.include_router(
    router,
    prefix="/api/v1",
    tags=["Fact Checking"]
)