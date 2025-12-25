"""
Summarizes text using Ollama with Phi-3 Mini model.
Uses Ollama HTTP API for better reliability and performance.
"""

import subprocess
import json
import requests
from typing import Optional
import logging
import time

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

# Ollama configuration
OLLAMA_MODEL = "phi3mini:latest"
OLLAMA_API_URL = "http://localhost:11434/api/generate"
OLLAMA_TIMEOUT = 90  # seconds (increased for slow hardware)


def _summarize_with_subprocess(prompt: str) -> Optional[str]:
    """
    Fallback method: Summarizes using subprocess (ollama run).
    
    Args:
        prompt: The prompt to send to Ollama
    
    Returns:
        Summarized text, or None if summarization fails
    """
    try:
        logger.info("Trying fallback subprocess method...")
        process = subprocess.Popen(
            ['ollama', 'run', OLLAMA_MODEL, prompt],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            bufsize=1
        )
        
        try:
            stdout, stderr = process.communicate(timeout=OLLAMA_TIMEOUT)
        except subprocess.TimeoutExpired:
            logger.error("Ollama subprocess timed out")
            process.kill()
            process.wait()
            return None
        
        if process.returncode != 0:
            logger.error(f"Ollama subprocess returned error code {process.returncode}")
            if stderr:
                logger.error(f"Error output: {stderr}")
            return None
        
        summary = stdout.strip()
        return summary if summary else None
        
    except Exception as e:
        logger.error(f"Fallback subprocess method also failed: {e}")
        return None


def check_ollama_available() -> bool:
    """
    Checks if Ollama is installed and the API server is running.
    
    Returns:
        True if Ollama API is available, False otherwise
    """
    # First check if ollama command exists
    try:
        result = subprocess.run(
            ['ollama', '--version'],
            capture_output=True,
            text=True,
            timeout=5
        )
        if result.returncode != 0:
            return False
    except (subprocess.TimeoutExpired, FileNotFoundError, Exception):
        return False
    
    # Then check if Ollama API server is running
    try:
        response = requests.get("http://localhost:11434/api/tags", timeout=3)
        return response.status_code == 200
    except Exception:
        return False


def summarize_text(text: str, max_length: int = 150) -> Optional[str]:
    """
    Summarizes text using Ollama Phi-3 Mini model via HTTP API.
    
    Args:
        text: Text to summarize
        max_length: Maximum length of summary in words (default: 150)
    
    Returns:
        Summarized text, or None if summarization fails
    """
    if not text or not isinstance(text, str) or len(text.strip()) == 0:
        logger.warning("Empty or invalid text provided for summarization")
        return None
    
    # Truncate text if too long (to avoid token limits on low-spec hardware)
    # Keep first 1500 characters for efficiency
    if len(text) > 1500:
        text = text[:1500] + "..."
        logger.info("Text truncated to 1500 characters for summarization")
    
    # Create a concise prompt
    prompt = f"""Summarize this text in {max_length} words or less. Focus on main points:

{text}

Summary:"""
    
    try:
        logger.info(f"Calling Ollama API for summarization (model: {OLLAMA_MODEL})...")
        
        # Use Ollama HTTP API
        payload = {
            "model": OLLAMA_MODEL,
            "prompt": prompt,
            "stream": False,
            "options": {
                "temperature": 0.7,
                "num_predict": 200  # Limit tokens for faster response
            }
        }
        
        response = requests.post(
            OLLAMA_API_URL,
            json=payload,
            timeout=OLLAMA_TIMEOUT
        )
        
        # Check if request was successful
        if response.status_code != 200:
            logger.error(f"Ollama API returned error: {response.status_code} - {response.text}")
            return None
        
        # Parse response
        result = response.json()
        summary = result.get('response', '').strip()
        
        if not summary:
            logger.warning("Ollama returned empty summary")
            return None
        
        logger.info("Summarization completed successfully")
        return summary
        
    except requests.exceptions.Timeout:
        logger.error(f"Ollama API request timed out after {OLLAMA_TIMEOUT} seconds")
        return None
    except requests.exceptions.ConnectionError:
        logger.error("Cannot connect to Ollama API. Make sure Ollama is running (ollama serve)")
        return None
    except Exception as e:
        logger.error(f"Error during summarization: {e}")
        # Fallback to subprocess method
        return _summarize_with_subprocess(prompt)


def summarize_article(article: dict) -> dict:
    """
    Summarizes an article's summary field.
    
    Args:
        article: Dictionary with 'title', 'summary', 'link' keys
    
    Returns:
        Article dictionary with summarized summary field
    """
    if not isinstance(article, dict):
        logger.warning("summarize_article received non-dict input")
        return article
    
    try:
        summarized_article = article.copy()
        
        # Get the text to summarize (use summary if available, otherwise title)
        text_to_summarize = article.get('summary', '')
        if not text_to_summarize:
            text_to_summarize = article.get('title', '')
        
        if not text_to_summarize:
            logger.warning("No text available for summarization")
            return summarized_article
        
        # Summarize the text
        summary = summarize_text(text_to_summarize)
        
        if summary:
            summarized_article['summary'] = summary
        else:
            logger.warning(f"Failed to summarize article: {article.get('title', 'Unknown')}")
            # Keep original summary if summarization fails
        
        return summarized_article
        
    except Exception as e:
        logger.error(f"Error summarizing article: {e}")
        return article


def summarize_articles(articles: list, max_articles: int = 10) -> list:
    """
    Summarizes multiple articles with rate limiting for low-spec hardware.
    
    Args:
        articles: List of article dictionaries
        max_articles: Maximum number of articles to summarize (default: 10)
    
    Returns:
        List of summarized article dictionaries
    """
    if not articles:
        logger.warning("No articles provided for summarization")
        return []
    
    # Limit number of articles to avoid overwhelming low-spec hardware
    articles_to_process = articles[:max_articles]
    logger.info(f"Summarizing {len(articles_to_process)} articles (limited from {len(articles)})")
    
    summarized_articles = []
    
    for i, article in enumerate(articles_to_process, 1):
        try:
            logger.info(f"Summarizing article {i}/{len(articles_to_process)}: {article.get('title', 'Unknown')[:50]}...")
            
            summarized = summarize_article(article)
            summarized_articles.append(summarized)
            
            # Small delay between requests to avoid overwhelming the system
            if i < len(articles_to_process):
                time.sleep(0.5)  # Reduced delay for faster processing
                
        except Exception as e:
            logger.error(f"Error processing article {i}: {e}")
            # Add original article if summarization fails
            summarized_articles.append(article)
            continue
    
    logger.info(f"Successfully summarized {len(summarized_articles)} articles")
    return summarized_articles


if __name__ == "__main__":
    # Test the module
    if check_ollama_available():
        test_text = "Artificial intelligence is transforming many industries. Machine learning algorithms can now process vast amounts of data and make predictions with high accuracy. Companies are using AI to improve customer service, optimize operations, and develop new products."
        summary = summarize_text(test_text)
        print(f"\nOriginal: {test_text}")
        print(f"\nSummary: {summary}")
    else:
        print("Ollama is not available. Please install it first.")

