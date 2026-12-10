from fastapi import FastAPI

from api.routes import router


app = FastAPI(
    title="Business Document Classification API",
    description="API for classifying business PDF documents and extracting information",
    version="1.0.0"
)


app.include_router(router, prefix="/api")


@app.get("/")
def home():

    return {
        "success": True,
        "message": "Business Document Classification API is running",
        "available_categories": [
            "complaint",
            "account_opening",
            "policy"
        ],
        "prediction_endpoint": "/api/predict",
        "documentation": "/docs"
    }


@app.get("/health")
def health_check():

    return {
        "success": True,
        "status": "healthy"
    }