import requests
from backend.config import GOOGLE_SEARCH_API_KEY, GOOGLE_SEARCH_ENGINE_ID


def find_articles(topic, max_results=3):
    """
    Search for news articles about a topic using Google Custom Search API.
    
    Args:
        topic: The search topic (e.g., "2024 Paris Olympics opening ceremony")
        max_results: Maximum number of articles to return (default: 3)
    
    Returns:
        List of dictionaries with keys: url, source, title
        Example: [{"url": "...", "source": "BBC", "title": "..."}, ...]
    
    Raises:
        Exception: If API call fails or returns no results
    """
    if not GOOGLE_SEARCH_API_KEY or not GOOGLE_SEARCH_ENGINE_ID:
        raise Exception("Google Search API credentials not configured")
    
    # Add "news article" to search query to get better results
    query = f'{topic} news article'
    
    # Google Custom Search API endpoint
    url = "https://www.googleapis.com/customsearch/v1"
    
    params = {
        "key": GOOGLE_SEARCH_API_KEY,
        "cx": GOOGLE_SEARCH_ENGINE_ID,
        "q": query,
        "num": max_results
    }
    
    try:
        print(f"DEBUG finder: Searching Google for: {query}", flush=True)
        response = requests.get(url, params=params)
        response.raise_for_status()
        
        data = response.json()
        print(f"DEBUG finder: Got {len(data.get('items', []))} results from Google", flush=True)
        
        # Extract article information from search results
        articles = []
        if "items" in data:
            for item in data["items"]:
                # Extract source from displayLink - skip "www" prefix
                display_link = item.get("displayLink", "")
                # Remove www. prefix and get the domain name
                clean_domain = display_link.replace("www.", "")
                # Get the main domain part (before first dot)
                source_parts = clean_domain.split(".")
                source = source_parts[0].title() if source_parts else ""
                
                if not source or source.lower() == "www":
                    # Fallback: try to extract from URL
                    url_parts = item.get("link", "").split("/")
                    if len(url_parts) > 2:
                        domain = url_parts[2].replace("www.", "")
                        source = domain.split(".")[0].title()
                
                articles.append({
                    "url": item.get("link", ""),
                    "source": source or "Unknown",
                    "title": item.get("title", "")
                })
        
        if not articles:
            raise Exception("No articles found for the given topic")
        
        return articles
    
    except requests.exceptions.RequestException as e:
        raise Exception(f"Failed to search for articles: {str(e)}")
    except KeyError as e:
        raise Exception(f"Unexpected API response format: {str(e)}")
