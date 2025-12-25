"""
Fetches AI news articles from RSS feeds.
Returns a list of dictionaries with title, summary, and link.
"""

import feedparser
from typing import List, Dict
import logging

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)


def fetch_rss_feed(feed_url: str, timeout: int = 10) -> List[Dict[str, str]]:
    """
    Fetches articles from a single RSS feed.
    
    Args:
        feed_url: URL of the RSS feed
        timeout: Request timeout in seconds (default: 10)
    
    Returns:
        List of dictionaries with 'title', 'summary', and 'link' keys
    """
    articles = []
    
    try:
        logger.info(f"Fetching RSS feed: {feed_url}")
        feed = feedparser.parse(feed_url)
        
        # Check if feed parsing was successful
        if feed.bozo and feed.bozo_exception:
            logger.warning(f"Feed parsing issue for {feed_url}: {feed.bozo_exception}")
            return articles
        
        # Check if feed has entries
        if not hasattr(feed, 'entries') or len(feed.entries) == 0:
            logger.warning(f"No entries found in feed: {feed_url}")
            return articles
        
        # Extract articles from feed
        for entry in feed.entries:
            try:
                # Get title, default to empty string if missing
                title = entry.get('title', '').strip()
                if not title:
                    logger.warning("Skipping entry with missing title")
                    continue
                
                # Get summary/description, default to empty string
                summary = entry.get('summary', entry.get('description', '')).strip()
                
                # Get link, default to empty string if missing
                link = entry.get('link', '').strip()
                if not link:
                    logger.warning(f"Skipping entry '{title}' with missing link")
                    continue
                
                articles.append({
                    'title': title,
                    'summary': summary,
                    'link': link
                })
                
            except Exception as e:
                logger.error(f"Error processing entry: {e}")
                continue
        
        logger.info(f"Successfully fetched {len(articles)} articles from {feed_url}")
        
    except Exception as e:
        logger.error(f"Error fetching RSS feed {feed_url}: {e}")
    
    return articles


def fetch_ai_news(feed_urls: List[str] = None) -> List[Dict[str, str]]:
    """
    Fetches AI news from multiple RSS feeds.
    
    Args:
        feed_urls: List of RSS feed URLs. If None, uses default AI news feeds.
    
    Returns:
        List of dictionaries with 'title', 'summary', and 'link' keys
    """
    # Default AI news RSS feeds if none provided
    if feed_urls is None:
        feed_urls = [
            'https://feeds.feedburner.com/oreilly/radar',
            'https://www.theverge.com/ai-artificial-intelligence/rss/index.xml',
            'https://techcrunch.com/tag/artificial-intelligence/feed/',
        ]
    
    all_articles = []
    
    logger.info(f"Fetching from {len(feed_urls)} RSS feeds")
    
    for feed_url in feed_urls:
        try:
            articles = fetch_rss_feed(feed_url)
            all_articles.extend(articles)
        except Exception as e:
            logger.error(f"Failed to fetch from {feed_url}: {e}")
            continue
    
    logger.info(f"Total articles fetched: {len(all_articles)}")
    
    # Remove duplicates based on link
    seen_links = set()
    unique_articles = []
    for article in all_articles:
        link = article.get('link', '')
        if link and link not in seen_links:
            seen_links.add(link)
            unique_articles.append(article)
    
    logger.info(f"Unique articles after deduplication: {len(unique_articles)}")
    
    return unique_articles


if __name__ == "__main__":
    # Test the module
    articles = fetch_ai_news()
    print(f"\nFetched {len(articles)} articles")
    if articles:
        print("\nFirst article:")
        print(f"Title: {articles[0]['title']}")
        print(f"Link: {articles[0]['link']}")

