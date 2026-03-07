import requests
import os
import logging
from typing import List, Dict

logger = logging.getLogger(__name__)

# Using a mock service for now to avoid requiring a real NewsAPI key immediately, 
# but structured for production NewsAPI integration.
class NewsService:
    def __init__(self):
        self.api_key = os.getenv("NEWS_API_KEY", "MOCK_KEY")
        self.base_url = "https://newsapi.org/v2/top-headlines"

    def fetch_trending_news(self) -> List[Dict]:
        """
        Fetch top news headlines. 
        In production, this would call NewsAPI.
        """
        # Mocking for immediate demo reliability
        mock_news = [
            {
                "title": "Federal Reserve signals potential rate cut in coming months",
                "source": "Financial Times",
                "description": "The Federal Reserve indicated a shift in policy today...",
                "text": "The Federal Reserve indicated a shift in policy today, suggesting that interest rate cuts could be on the horizon if inflation continues to cool."
            },
            {
                "title": "NASA's James Webb Telescope discovers water vapor on distant exoplanet",
                "source": "Space.com",
                "description": "Astronomers using the James Webb Space Telescope have found...",
                "text": "Astronomers using the James Webb Space Telescope have found evidence of water vapor in the atmosphere of a rocky exoplanet orbiting a nearby star."
            },
            {
                "title": "New study suggests coffee drinkers live longer",
                "source": "HealthLine",
                "description": "A long-term study published in a major medical journal...",
                "text": "A long-term study published in a major medical journal indicates that regular coffee consumption may be linked to a lower risk of early death."
            }
        ]
        return mock_news

news_service = NewsService()

def get_news_service():
    return news_service
