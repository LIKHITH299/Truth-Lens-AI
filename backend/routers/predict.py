from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from services.prediction_service import predict_news
from services.news_service import get_news_service
from typing import List
import logging

logger = logging.getLogger(__name__)

router = APIRouter()

class NewsRequest(BaseModel):
    text: str

class LiveNewsResponse(BaseModel):
    title: str
    source: str
    prediction: str
    confidence: float

@router.post("/predict")
async def predict(request: NewsRequest):
    if not request.text.strip():
        raise HTTPException(status_code=400, detail="Please enter a valid news article.")
    
    try:
        result = predict_news(request.text)
        
        if result["status"] == "invalid":
            raise HTTPException(status_code=400, detail=result["message"])
        if result["status"] == "unsupported":
            raise HTTPException(status_code=422, detail=result["message"])
            
        return result["data"]
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Prediction error: {e}")
        raise HTTPException(status_code=500, detail="An internal error occurred during analysis.")

@router.get("/trending-verification", response_model=List[LiveNewsResponse])
async def get_trending_verification():
    """
    Fetch live news and verify them instantly
    """
    try:
        service = get_news_service()
        articles = service.fetch_trending_news()
        
        verified_results = []
        for article in articles:
            # Predict
            pred_result = predict_news(article['text'])
            if pred_result["status"] == "success":
                verified_results.append({
                    "title": article['title'],
                    "source": article['source'],
                    "prediction": pred_result["data"]["label"],
                    "confidence": pred_result["data"]["confidence"]
                })
        
        return verified_results
    except Exception as e:
        logger.error(f"Trending verification error: {e}")
        raise HTTPException(status_code=500, detail="Failed to fetch and verify trending news.")
