import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Google Gemini API key for framing analysis
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

# Google Custom Search API credentials
GOOGLE_SEARCH_API_KEY = os.getenv("GOOGLE_SEARCH_API_KEY")
GOOGLE_SEARCH_ENGINE_ID = os.getenv("GOOGLE_SEARCH_ENGINE_ID")


def validate_config():
    """
    Check if all required API keys are present.
    Returns list of missing keys, empty list if all present.
    """
    missing = []
    
    if not GEMINI_API_KEY:
        missing.append("GEMINI_API_KEY")
    if not GOOGLE_SEARCH_API_KEY:
        missing.append("GOOGLE_SEARCH_API_KEY")
    if not GOOGLE_SEARCH_ENGINE_ID:
        missing.append("GOOGLE_SEARCH_ENGINE_ID")
    
    return missing
