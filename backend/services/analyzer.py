import json
from google.genai import Client

from backend.config import GEMINI_API_KEY
from backend.utils.prompts import get_framing_analysis_prompt


def analyze_framing(article_text):
    """
    Analyze an article for framing signals using Google Gemini API.
    
    Args:
        article_text: The full text of the article to analyze
    
    Returns:
        Dictionary with framing analysis containing all 5 signals:
        - evaluative_language
        - agent_emphasis
        - quoted_sources
        - causal_framing
        - headline_framing
    
    Raises:
        Exception: If API call fails or response cannot be parsed
    """
    if not GEMINI_API_KEY:
        raise Exception("Gemini API key not configured")

    # Initialize Gemini API client
    client = Client(api_key=GEMINI_API_KEY)

    # Get the prompt for framing analysis
    prompt = get_framing_analysis_prompt(article_text)
    
    # DEBUG: Log the prompt being sent
    print("=" * 60, flush=True)
    print("DEBUG: Sending prompt to Gemini", flush=True)
    print(f"DEBUG: Article text length: {len(article_text)} chars", flush=True)
    print("=" * 60, flush=True)

    try:
        # Generate response
        response = client.models.generate_content(
            model='gemini-2.0-flash',
            contents=prompt
        )

        # Extract text from response
        response_text = response.text
        
        # DEBUG: Log the raw response
        print("=" * 60, flush=True)
        print("DEBUG: Raw Gemini response:", flush=True)
        print(response_text[:2000] if len(response_text) > 2000 else response_text, flush=True)
        print("=" * 60, flush=True)
        
        # Try to extract JSON from the response
        # The AI might wrap JSON in markdown code blocks
        if "```json" in response_text:
            # Extract JSON from markdown code block
            start = response_text.find("```json") + 7
            end = response_text.find("```", start)
            json_str = response_text[start:end].strip()
        elif "```" in response_text:
            # Extract JSON from generic code block
            start = response_text.find("```") + 3
            end = response_text.find("```", start)
            json_str = response_text[start:end].strip()
        else:
            # Assume the whole response is JSON
            json_str = response_text.strip()
        
        # Parse JSON
        try:
            analysis = json.loads(json_str)
        except json.JSONDecodeError as e:
            print(f"DEBUG: JSON decode error: {e}", flush=True)
            print(f"DEBUG: Attempted to parse: {json_str[:500]}...", flush=True)
            # If JSON parsing fails, try to find JSON object in the text
            start = response_text.find("{")
            end = response_text.rfind("}") + 1
            if start >= 0 and end > start:
                json_str = response_text[start:end]
                analysis = json.loads(json_str)
            else:
                raise Exception("Could not parse JSON from AI response")
        
        # DEBUG: Log the parsed analysis
        print("=" * 60, flush=True)
        print("DEBUG: Parsed analysis structure:", flush=True)
        for key in analysis:
            value = analysis[key]
            if isinstance(value, dict):
                print(f"  {key}: {list(value.keys())}", flush=True)
                for subkey, subval in value.items():
                    if isinstance(subval, list):
                        print(f"    {subkey}: list with {len(subval)} items", flush=True)
                        if subval:
                            print(f"      First item: {subval[0]}", flush=True)
                    else:
                        print(f"    {subkey}: {type(subval).__name__} = {str(subval)[:100]}", flush=True)
            else:
                print(f"  {key}: {type(value).__name__}", flush=True)
        print("=" * 60, flush=True)
        
        # Validate that we got the expected structure
        required_keys = ["evaluative_language", "agent_emphasis", "quoted_sources", 
                        "causal_framing", "headline_framing"]
        for key in required_keys:
            if key not in analysis:
                print(f"DEBUG: Missing required key: {key}", flush=True)
                raise Exception(f"Missing required framing signal: {key}")
        
        # Ensure new meta-analysis fields exist with defaults if missing
        if "quick_take" not in analysis:
            print("DEBUG: quick_take missing, adding default", flush=True)
            analysis["quick_take"] = "Analysis summary not available."
        
        if "notable_absences" not in analysis or not isinstance(analysis["notable_absences"], list):
            print("DEBUG: notable_absences missing or invalid, adding default", flush=True)
            analysis["notable_absences"] = ["Unable to determine notable absences from this analysis."]
        
        if "reading_recommendations" not in analysis or not isinstance(analysis["reading_recommendations"], list):
            print("DEBUG: reading_recommendations missing or invalid, adding default", flush=True)
            analysis["reading_recommendations"] = [
                {"type": "Alternative perspective", "search_term": "topic different viewpoint"}
            ]
        
        return analysis
    
    except Exception as e:
        error_msg = str(e)
        print(f"DEBUG: Gemini API error: {error_msg}", flush=True)
        
        # Provide more user-friendly error messages for common issues
        if "429" in error_msg or "RESOURCE_EXHAUSTED" in error_msg or "quota exceeded" in error_msg.lower():
            print("DEBUG: Rate limited - raising exception instead of mock data", flush=True)
            raise Exception("RATE_LIMITED: Gemini API rate limit exceeded. Please wait a minute and try again.")
        elif "403" in error_msg or "PERMISSION_DENIED" in error_msg:
            raise Exception("Gemini API access denied. Please check your API key and billing setup.")
        elif "400" in error_msg or "INVALID_ARGUMENT" in error_msg:
            raise Exception("Invalid request to Gemini API. Please check your API key format.")
        else:
            raise Exception(f"Failed to analyze framing: {error_msg}")
