from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from model.predict import predict_news
from model.predict_hybrid import predict_news_hybrid
from news_fetcher import get_news_fetcher
import uvicorn
import logging
from typing import List, Dict

# Setup logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(title="Fake News Detection API")

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify the frontend URL
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class NewsRequest(BaseModel):
    text: str

class PredictionResponse(BaseModel):
    prediction: str
    confidence: float

class LiveNewsResponse(BaseModel):
    news: str
    prediction: str
    confidence: float

@app.get("/")
async def root():
    return {"message": "Fake News Detection API is running"}

@app.post("/predict", response_model=PredictionResponse)
async def predict(request: NewsRequest):
    if not request.text.strip():
        raise HTTPException(status_code=400, detail="Text cannot be empty")
    
    try:
        # Use hybrid prediction for more balanced results
        prediction, confidence = predict_news_hybrid(request.text)
        return {
            "prediction": prediction,
            "confidence": confidence
        }
    except FileNotFoundError as e:
        logger.error(f"Model files not found: {e}")
        raise HTTPException(status_code=500, detail="ML model not ready. Please wait for training to complete.")
    except Exception as e:
        logger.error(f"Prediction error: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/verify-live-news", response_model=List[LiveNewsResponse])
async def verify_live_news():
    """
    Fetch real-time news from NewsAPI and verify using existing ML model
    Integrates with existing predict_news() function without modifying model logic
    """
    try:
        # Get news fetcher instance
        news_fetcher = get_news_fetcher()
        
        # Fetch live news articles
        articles = news_fetcher.fetch_live_news()
        
        if not articles:
            logger.warning("No articles fetched from NewsAPI")
            raise HTTPException(status_code=404, detail="No news articles available")
        
        # Process each article through existing ML model
        results = []
        for article in articles:
            try:
                # Use hybrid prediction for more balanced results
                prediction, confidence = predict_news_hybrid(article['combined_text'])
                
                # Create response object
                result = LiveNewsResponse(
                    news=article['combined_text'],
                    prediction=prediction,
                    confidence=confidence
                )
                results.append(result)
                
            except Exception as e:
                logger.error(f"Error processing article: {e}")
                # Continue processing other articles even if one fails
                continue
        
        if not results:
            raise HTTPException(status_code=500, detail="Failed to process any news articles")
        
        logger.info(f"Successfully processed {len(results)} articles")
        return results
        
    except FileNotFoundError as e:
        logger.error(f"Model files not found: {e}")
        raise HTTPException(status_code=500, detail="ML model not ready. Please wait for training to complete.")
    except HTTPException:
        # Re-raise HTTP exceptions as-is
        raise
    except Exception as e:
        logger.error(f"Live news verification error: {e}")
        raise HTTPException(status_code=500, detail="Failed to verify live news")

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
