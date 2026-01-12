from newspaper import Article
import requests
from bs4 import BeautifulSoup
from datetime import datetime
from urllib.parse import urlparse


def is_scrapeable_url(url):
    """
    Check if URL is from a known problematic domain that shouldn't be scraped.
    
    Args:
        url: The URL to check
        
    Returns:
        True if URL should be scraped, False if it's from a problematic domain
    """
    problematic_domains = [
        'facebook.com',
        'twitter.com',
        'x.com',
        'instagram.com',
        'linkedin.com',
        'youtube.com',
        'tiktok.com'
    ]
    
    parsed = urlparse(url)
    domain = parsed.netloc.lower().replace('www.', '')
    
    for bad_domain in problematic_domains:
        if bad_domain in domain:
            print(f"DEBUG scraper: Skipping problematic domain: {domain}", flush=True)
            return False
    
    return True


def scrape_with_beautifulsoup(url):
    """
    Fallback scraping method using requests + BeautifulSoup.
    
    Args:
        url: The URL of the article to scrape
        
    Returns:
        Dictionary with keys: headline, author, publish_date, full_text
    """
    print(f"DEBUG scraper: Attempting BeautifulSoup fallback for {url}", flush=True)
    
    try:
        # Fetch HTML with proper headers
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        }
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
        
        # Parse with BeautifulSoup
        soup = BeautifulSoup(response.content, 'lxml')
        
        # Remove script, style, nav, footer elements
        for element in soup(['script', 'style', 'nav', 'footer', 'header', 'aside']):
            element.decompose()
        
        # Try to find article content using common selectors
        article_content = None
        selectors = [
            'article',
            '.article-body',
            '.post-content',
            '.entry-content',
            '.article-content',
            '.story-body',
            'main',
            '[role="article"]',
            '.content',
            '.post'
        ]
        
        for selector in selectors:
            article_content = soup.select_one(selector)
            if article_content:
                print(f"DEBUG scraper: Found content with selector: {selector}", flush=True)
                break
        
        # If no article tag found, try to find main content area
        if not article_content:
            article_content = soup.find('main') or soup.find('body')
        
        # Extract text from paragraphs
        if article_content:
            # Get all paragraphs
            paragraphs = article_content.find_all('p')
            full_text = '\n\n'.join([p.get_text(strip=True) for p in paragraphs if p.get_text(strip=True)])
            
            # If paragraphs don't give enough text, get all text
            if len(full_text.strip()) < 200:
                full_text = article_content.get_text(separator='\n\n', strip=True)
        else:
            # Last resort: get all text from body
            body = soup.find('body')
            if body:
                full_text = body.get_text(separator='\n\n', strip=True)
            else:
                full_text = soup.get_text(separator='\n\n', strip=True)
        
        # Extract headline
        headline = ""
        # Try h1 first
        h1 = soup.find('h1')
        if h1:
            headline = h1.get_text(strip=True)
        
        # Try title tag if no h1
        if not headline:
            title_tag = soup.find('title')
            if title_tag:
                headline = title_tag.get_text(strip=True)
        
        # Try meta tags
        if not headline:
            og_title = soup.find('meta', property='og:title')
            if og_title:
                headline = og_title.get('content', '')
        
        # Extract author
        author = ""
        # Try meta tags first
        author_meta = soup.find('meta', {'name': 'author'}) or soup.find('meta', property='article:author')
        if author_meta:
            author = author_meta.get('content', '')
        
        # Try common author class selectors
        if not author:
            author_selectors = ['.author', '.byline', '.writer', '[rel="author"]']
            for selector in author_selectors:
                author_elem = soup.select_one(selector)
                if author_elem:
                    author = author_elem.get_text(strip=True)
                    break
        
        # Extract publish date
        publish_date = ""
        # Try meta tags
        date_meta = soup.find('meta', property='article:published_time') or \
                   soup.find('meta', {'name': 'publish-date'}) or \
                   soup.find('meta', {'name': 'date'})
        if date_meta:
            date_str = date_meta.get('content', '')
            try:
                # Try to parse ISO format
                publish_date = datetime.fromisoformat(date_str.replace('Z', '+00:00')).isoformat()
            except:
                publish_date = date_str
        
        # Try time element
        if not publish_date:
            time_elem = soup.find('time')
            if time_elem:
                datetime_attr = time_elem.get('datetime') or time_elem.get_text(strip=True)
                if datetime_attr:
                    try:
                        publish_date = datetime.fromisoformat(datetime_attr.replace('Z', '+00:00')).isoformat()
                    except:
                        publish_date = datetime_attr
        
        result = {
            "headline": headline,
            "author": author,
            "publish_date": publish_date,
            "full_text": full_text.strip()
        }
        
        print(f"DEBUG scraper: BeautifulSoup extracted - headline: '{result['headline'][:50]}...', text length: {len(result['full_text'])}", flush=True)
        
        return result
        
    except Exception as e:
        print(f"DEBUG scraper: BeautifulSoup fallback FAILED - {str(e)}", flush=True)
        raise Exception(f"BeautifulSoup fallback failed: {str(e)}")


def scrape_article(url):
    """
    Extract article content from a URL using newspaper3k library.
    
    Args:
        url: The URL of the article to scrape
    
    Returns:
        Dictionary with keys: headline, author, publish_date, full_text
        Example: {
            "headline": "...",
            "author": "...",
            "publish_date": "...",
            "full_text": "..."
        }
    
    Raises:
        Exception: If scraping fails or article cannot be parsed
    """
    # Check if URL is scrapeable
    if not is_scrapeable_url(url):
        raise Exception(f"URL from problematic domain (social media/video platform) - cannot scrape")
    
    newspaper_result = None
    newspaper_error = None
    
    # Try newspaper3k first
    try:
        print(f"DEBUG scraper: Attempting to scrape {url} with newspaper3k", flush=True)
        
        # Create Article object with config for better scraping
        article = Article(url, fetch_images=False)
        
        # Download and parse the article
        print(f"DEBUG scraper: Downloading article...", flush=True)
        article.download()
        
        print(f"DEBUG scraper: Parsing article...", flush=True)
        article.parse()
        
        # Extract article information
        newspaper_result = {
            "headline": article.title or "",
            "author": ", ".join(article.authors) if article.authors else "",
            "publish_date": article.publish_date.isoformat() if article.publish_date else "",
            "full_text": article.text or ""
        }
        
        print(f"DEBUG scraper: newspaper3k extracted - headline: '{newspaper_result['headline'][:50]}...', text length: {len(newspaper_result['full_text'])}", flush=True)
        
        # Check if content is sufficient (at least 200 chars)
        if newspaper_result["full_text"] and len(newspaper_result["full_text"].strip()) >= 200:
            # If no headline, use first 100 chars of text
            if not newspaper_result["headline"]:
                newspaper_result["headline"] = newspaper_result["full_text"][:100].split('.')[0] + "..."
                print(f"DEBUG scraper: No headline found, using text excerpt", flush=True)
            
            print(f"DEBUG scraper: newspaper3k succeeded with sufficient content", flush=True)
            return newspaper_result
        else:
            # Content too short, will try fallback
            print(f"DEBUG scraper: newspaper3k content too short ({len(newspaper_result['full_text'])} chars), trying BeautifulSoup fallback", flush=True)
            newspaper_error = f"Content too short ({len(newspaper_result['full_text'])} chars)"
    
    except Exception as e:
        print(f"DEBUG scraper: newspaper3k FAILED - {str(e)}", flush=True)
        newspaper_error = str(e)
    
    # Try BeautifulSoup fallback
    try:
        print(f"DEBUG scraper: Attempting BeautifulSoup fallback", flush=True)
        bs_result = scrape_with_beautifulsoup(url)
        
        # Validate BeautifulSoup result
        if bs_result["full_text"] and len(bs_result["full_text"].strip()) >= 50:
            # If no headline, use first 100 chars of text
            if not bs_result["headline"]:
                bs_result["headline"] = bs_result["full_text"][:100].split('.')[0] + "..."
                print(f"DEBUG scraper: No headline found in BeautifulSoup result, using text excerpt", flush=True)
            
            print(f"DEBUG scraper: BeautifulSoup fallback succeeded", flush=True)
            return bs_result
        else:
            raise Exception(f"BeautifulSoup extracted content too short ({len(bs_result['full_text'])} chars)")
    
    except Exception as bs_error:
        print(f"DEBUG scraper: BeautifulSoup fallback also FAILED - {str(bs_error)}", flush=True)
        
        # Both methods failed - raise comprehensive error
        error_msg = f"Failed to scrape article from {url}. "
        if newspaper_error:
            error_msg += f"newspaper3k error: {newspaper_error}. "
        error_msg += f"BeautifulSoup fallback error: {str(bs_error)}"
        
        raise Exception(error_msg)
