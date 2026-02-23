"""
Real-time News Fetcher Module
Integrates with NewsAPI to fetch live news articles for verification
Uses existing ML model for prediction without modifying model logic
"""

import requests
import logging
from typing import List, Dict, Optional
from datetime import datetime

# Setup logging
logger = logging.getLogger(__name__)

class NewsFetcher:
    """
    Fetches real-time news from NewsAPI and formats for ML model prediction
    Integrates with existing predict_news() function without model modifications
    """
    
    def __init__(self, api_key: str):
        """
        Initialize NewsFetcher with API key
        
        Args:
            api_key: NewsAPI key for authentication
        """
        self.api_key = api_key
        self.base_url = "https://newsapi.org/v2/everything"
        
    def fetch_live_news(self, query: str = "news", language: str = "en", 
                        page_size: int = 100, sort_by: str = "publishedAt") -> Optional[List[Dict]]:
        """
        Fetch real-time news articles from NewsAPI
        
        Args:
            query: Search query for news articles
            language: Language code for articles
            page_size: Number of articles to fetch
            sort_by: Sorting criteria (publishedAt, relevance, etc.)
            
        Returns:
            List of news articles with title, description, and metadata
            None if API request fails
        """
        try:
            # Construct API URL with parameters
            url = f"{self.base_url}"
            params = {
                'q': query,
                'language': language,
                'sortBy': sort_by,
                'pageSize': page_size,
                'apiKey': self.api_key
            }
            
            # Make API request
            response = requests.get(url, params=params, timeout=10)
            response.raise_for_status()
            
            data = response.json()
            
            # Check if articles exist
            if 'articles' not in data or not data['articles']:
                logger.warning("No articles found in API response")
                return None
                
            # Process and format articles
            articles = []
            for article in data['articles']:
                # Handle None values safely
                title = article.get('title') or ''
                description = article.get('description') or ''
                
                title = str(title).strip()
                description = str(description).strip()
                
                # Skip if both title and description are empty
                if not title and not description:
                    continue
                    
                # Combine title and description for better prediction
                combined_text = f"{title} {description}".strip()
                
                # Skip if combined text is too short
                if len(combined_text.split()) < 5:
                    continue
                
                # Create article object with relevant fields
                article_data = {
                    'title': title,
                    'description': description,
                    'combined_text': combined_text,
                    'source': article.get('source', {}).get('name', 'Unknown'),
                    'published_at': article.get('publishedAt', ''),
                    'url': article.get('url', '')
                }
                
                articles.append(article_data)
                
            logger.info(f"Successfully fetched {len(articles)} articles from NewsAPI")
            return articles
            
        except requests.exceptions.RequestException as e:
            logger.error(f"API request failed: {e}")
            return None
        except requests.exceptions.Timeout:
            logger.error("API request timed out")
            return None
        except Exception as e:
            logger.error(f"Unexpected error fetching news: {e}")
            return None
    
    def get_news_text_for_prediction(self, articles: List[Dict]) -> List[str]:
        """
        Extract news text for ML model prediction
        
        Args:
            articles: List of article dictionaries
            
        Returns:
            List of combined text strings for prediction
        """
        if not articles:
            return []
            
        return [article['combined_text'] for article in articles]


# Global instance for reuse
_news_fetcher_instance = None

def get_news_fetcher(api_key: str = "6aa042f2b13f40439a36c4ba61e01741") -> NewsFetcher:
    """
    Get or create NewsFetcher instance (singleton pattern)
    
    Args:
        api_key: NewsAPI key for authentication
        
    Returns:
        NewsFetcher instance
    """
    global _news_fetcher_instance
    
    if _news_fetcher_instance is None:
        _news_fetcher_instance = NewsFetcher(api_key)
        
    return _news_fetcher_instance


if __name__ == "__main__":
    # Test the news fetcher
    logging.basicConfig(level=logging.INFO)
    
    fetcher = get_news_fetcher()
    articles = fetcher.fetch_live_news()
    
    if articles:
        print(f"Fetched {len(articles)} articles:")
        for i, article in enumerate(articles[:5], 1):  # Show first 5
            print(f"\n{i}. {article['title']}")
            print(f"   {article['description'][:100]}...")
            print(f"   Source: {article['source']}")
    else:
        print("Failed to fetch articles")
