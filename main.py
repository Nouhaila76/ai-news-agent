"""
Main entry point for the AI News Agent.
Orchestrates the full pipeline: fetch -> clean -> summarize -> generate report.
"""

import logging
import sys

# Import our modules
from fetch_ai_news import fetch_ai_news
from clean_text import clean_article
from summarize import summarize_articles, check_ollama_available
from generate_report import generate_report

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.StreamHandler(sys.stdout)
    ]
)
logger = logging.getLogger(__name__)


def main():
    """
    Main function that orchestrates the AI News Agent pipeline.
    """
    logger.info("="*70)
    logger.info("AI News Agent - Starting Pipeline")
    logger.info("="*70)
    
    try:
        # Step 1: Fetch AI news from RSS feeds
        logger.info("\n[Step 1/4] Fetching AI news from RSS feeds...")
        articles = fetch_ai_news()
        
        if not articles:
            logger.warning("No articles fetched. Exiting.")
            # Still generate an empty report
            generate_report([])
            return
        
        logger.info(f"✓ Fetched {len(articles)} articles")
        
        # Step 2: Clean article text
        logger.info("\n[Step 2/4] Cleaning article text...")
        cleaned_articles = []
        for i, article in enumerate(articles, 1):
            try:
                cleaned = clean_article(article)
                cleaned_articles.append(cleaned)
            except Exception as e:
                logger.error(f"Error cleaning article {i}: {e}")
                # Keep original article if cleaning fails
                cleaned_articles.append(article)
        
        logger.info(f"✓ Cleaned {len(cleaned_articles)} articles")
        
        # Step 3: Summarize articles using Ollama
        logger.info("\n[Step 3/4] Summarizing articles with Ollama...")
        
        # Check if Ollama is available
        if not check_ollama_available():
            logger.warning("Ollama is not available. Skipping summarization.")
            logger.info("Articles will be included with original summaries.")
            summarized_articles = cleaned_articles
        else:
            # Summarize articles (limit to 10 for low-spec hardware)
            summarized_articles = summarize_articles(cleaned_articles, max_articles=10)
            logger.info(f"✓ Summarized {len(summarized_articles)} articles")
        
        # Step 4: Generate report
        logger.info("\n[Step 4/4] Generating daily report...")
        report_path = generate_report(summarized_articles)
        logger.info(f"✓ Report generated: {report_path}")
        
        # Success message
        logger.info("\n" + "="*70)
        logger.info("Pipeline completed successfully!")
        logger.info(f"Report saved to: {report_path}")
        logger.info("="*70)
        
    except KeyboardInterrupt:
        logger.info("\n\nPipeline interrupted by user.")
        sys.exit(1)
    except Exception as e:
        logger.error(f"\nFatal error in pipeline: {e}", exc_info=True)
        sys.exit(1)


if __name__ == "__main__":
    main()

