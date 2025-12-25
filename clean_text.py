"""
Cleans HTML content and normalizes text.
Uses BeautifulSoup4 to remove HTML tags and normalize whitespace.
"""

from bs4 import BeautifulSoup
import re
from typing import Optional
import logging

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)


def clean_html(html_content: str) -> str:
    """
    Removes HTML tags and extracts clean text.
    
    Args:
        html_content: String containing HTML content
    
    Returns:
        Clean text without HTML tags
    """
    if not html_content or not isinstance(html_content, str):
        return ""
    
    try:
        # Parse HTML with BeautifulSoup
        soup = BeautifulSoup(html_content, 'html.parser')
        
        # Remove script and style elements
        for script in soup(["script", "style"]):
            script.decompose()
        
        # Get text content
        text = soup.get_text()
        
        return text
        
    except Exception as e:
        logger.error(f"Error cleaning HTML: {e}")
        # Fallback: use regex to remove HTML tags
        return re.sub(r'<[^>]+>', '', html_content)


def normalize_text(text: str) -> str:
    """
    Normalizes text by:
    - Removing extra whitespace
    - Normalizing line breaks
    - Trimming leading/trailing whitespace
    
    Args:
        text: Raw text string
    
    Returns:
        Normalized text string
    """
    if not text or not isinstance(text, str):
        return ""
    
    try:
        # Replace multiple whitespace with single space
        text = re.sub(r'\s+', ' ', text)
        
        # Replace multiple newlines with single newline
        text = re.sub(r'\n\s*\n+', '\n\n', text)
        
        # Strip leading and trailing whitespace
        text = text.strip()
        
        return text
        
    except Exception as e:
        logger.error(f"Error normalizing text: {e}")
        return text.strip() if text else ""


def clean_text(text: str) -> str:
    """
    Main function to clean text: removes HTML and normalizes.
    
    Args:
        text: Raw text that may contain HTML
    
    Returns:
        Clean, normalized text
    """
    if not text:
        return ""
    
    try:
        # First, remove HTML tags
        cleaned = clean_html(text)
        
        # Then, normalize the text
        normalized = normalize_text(cleaned)
        
        return normalized
        
    except Exception as e:
        logger.error(f"Error in clean_text: {e}")
        # Fallback: return original text stripped
        return text.strip() if text else ""


def clean_article(article: dict) -> dict:
    """
    Cleans the summary field of an article dictionary.
    
    Args:
        article: Dictionary with 'title', 'summary', 'link' keys
    
    Returns:
        Article dictionary with cleaned summary
    """
    if not isinstance(article, dict):
        logger.warning("clean_article received non-dict input")
        return article
    
    try:
        cleaned_article = article.copy()
        
        # Clean the summary field
        if 'summary' in cleaned_article:
            cleaned_article['summary'] = clean_text(cleaned_article['summary'])
        
        # Also clean title if it contains HTML
        if 'title' in cleaned_article:
            cleaned_article['title'] = clean_text(cleaned_article['title'])
        
        return cleaned_article
        
    except Exception as e:
        logger.error(f"Error cleaning article: {e}")
        return article


if __name__ == "__main__":
    # Test the module
    test_html = "<p>This is <b>bold</b> text with <a href='#'>links</a>.</p>"
    cleaned = clean_text(test_html)
    print(f"Original: {test_html}")
    print(f"Cleaned: {cleaned}")

