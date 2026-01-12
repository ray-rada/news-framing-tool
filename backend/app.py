from flask import Flask, request, jsonify
from flask_cors import CORS
from backend.config import validate_config
from backend.services.article_finder import find_articles
from backend.services.scraper import scrape_article
from backend.services.analyzer import analyze_framing

app = Flask(__name__)
CORS(app)  # Enable CORS for frontend


@app.route('/api/health', methods=['GET'])
def health_check():
    """Simple health check endpoint."""
    return jsonify({"status": "ok"})


@app.route('/api/analyze', methods=['POST'])
def analyze_topic():
    """
    Main endpoint: takes a topic, finds articles, scrapes them, and analyzes framing.
    
    Expected request body:
    {
        "topic": "2024 Paris Olympics opening ceremony"
    }
    
    Returns:
    {
        "topic": "...",
        "articles": [
            {
                "url": "...",
                "source": "...",
                "title": "...",
                "headline": "...",
                "author": "...",
                "publish_date": "...",
                "framing_analysis": {
                    "evaluative_language": {...},
                    "agent_emphasis": {...},
                    "quoted_sources": {...},
                    "causal_framing": {...},
                    "headline_framing": {...}
                }
            },
            ...
        ]
    }
    """
    try:
        # Validate API keys are configured
        missing_keys = validate_config()
        print(f"DEBUG: validate_config() returns missing keys: {missing_keys}", flush=True)
        if missing_keys:
            return jsonify({
                "error": "API keys not configured",
                "details": f"Missing keys: {', '.join(missing_keys)}"
            }), 500
        
        # Get topic from request
        data = request.get_json()
        if not data or "topic" not in data:
            return jsonify({
                "error": "Invalid request",
                "details": "Missing 'topic' field in request body"
            }), 400
        
        topic = data["topic"].strip()
        if not topic:
            return jsonify({
                "error": "Invalid request",
                "details": "Topic cannot be empty"
            }), 400
        
        # Step 1: Find articles (search for 3 to allow fallback if one fails)
        print(f"DEBUG: Finding articles for topic: {topic}", flush=True)
        articles_info = find_articles(topic, max_results=3)
        print(f"DEBUG: Found {len(articles_info)} articles", flush=True)

        # Step 2 & 3: Scrape and analyze each article
        results = []
        errors = []  # Collect error messages
        for article_info in articles_info:
            print(f"DEBUG: Processing article: {article_info.get('url', 'unknown')}", flush=True)
            try:
                # Scrape article content
                scraped = scrape_article(article_info["url"])
                
                # Analyze framing
                framing_analysis = analyze_framing(scraped["full_text"])
                
                # Combine all information
                result = {
                    "url": article_info["url"],
                    "source": article_info["source"],
                    "title": article_info["title"],
                    "headline": scraped["headline"],
                    "author": scraped["author"],
                    "publish_date": scraped["publish_date"],
                    "framing_analysis": framing_analysis
                }
                
                results.append(result)
            
            except Exception as e:
                # If one article fails, log detailed error but continue with others
                import traceback
                error_msg = str(e)
                error_type = type(e).__name__
                
                print("=" * 50, flush=True)
                print(f"ERROR processing article: {article_info.get('url', 'unknown')}", flush=True)
                print(f"Error type: {error_type}", flush=True)
                print(f"Error message: {error_msg}", flush=True)
                print("Full traceback:", flush=True)
                traceback.print_exc()
                print("=" * 50, flush=True)
                
                # Collect error for user feedback
                errors.append(f"{error_type}: {error_msg}")
                continue
        
        # Check if we got any successful results
        if not results:
            error_details = "Could not successfully scrape or analyze any articles."
            if errors:
                error_details += f" Errors: {'; '.join(errors[:3])}"  # Show up to 3 errors
                if len(errors) > 3:
                    error_details += f" (and {len(errors) - 3} more)"
            return jsonify({
                "error": "Failed to process articles",
                "details": error_details
            }), 500
        
        # Build response with metadata
        response_data = {
            "topic": topic,
            "articles": results,
            "metadata": {
                "articles_requested": len(articles_info),
                "articles_processed": len(results),
                "rate_limited": len(articles_info) < 3,
                "message": "Free tier API limits apply. Upgrade for more articles." if len(results) == 1 else None
            }
        }
        
        # DEBUG: Log the full response structure
        print("=" * 50, flush=True)
        print("DEBUG: Full API Response Structure:", flush=True)
        import json
        print(json.dumps(response_data, indent=2, default=str), flush=True)
        print("=" * 50, flush=True)
        
        return jsonify(response_data)
    
    except Exception as e:
        return jsonify({
            "error": "Internal server error",
            "details": str(e)
        }), 500


if __name__ == '__main__':
    app.run(debug=True, port=5000)
