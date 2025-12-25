"""
Generates a daily AI news report in a clean text format.
Creates rapport_AI_du_jour.txt with nicely formatted content.
"""

from datetime import datetime
from typing import List, Dict
import logging
import os

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

# Report filename
REPORT_FILENAME = "rapport_AI_du_jour.txt"


def format_article(article: dict, index: int) -> str:
    """
    Formats a single article for the report.
    
    Args:
        article: Dictionary with 'title', 'summary', 'link' keys
        index: Article number in the report
    
    Returns:
        Formatted article string
    """
    title = article.get('title', 'No Title')
    summary = article.get('summary', 'No summary available.')
    link = article.get('link', '')
    
    # Format the article
    formatted = f"\n{'='*70}\n"
    formatted += f"Article {index}\n"
    formatted += f"{'='*70}\n\n"
    formatted += f"Title: {title}\n\n"
    formatted += f"Summary:\n{summary}\n\n"
    
    if link:
        formatted += f"Link: {link}\n"
    
    formatted += f"\n{'-'*70}\n"
    
    return formatted


def generate_report(articles: List[Dict[str, str]], output_file: str = None) -> str:
    """
    Generates a daily AI news report from articles.
    
    Args:
        articles: List of article dictionaries
        output_file: Output file path (default: rapport_AI_du_jour.txt)
    
    Returns:
        Path to the generated report file
    """
    if output_file is None:
        output_file = REPORT_FILENAME
    
    if not articles:
        logger.warning("No articles provided for report generation")
        # Create empty report
        report_content = create_report_header(0)
        report_content += "\n\nNo articles found today.\n"
        write_report_file(output_file, report_content)
        return output_file
    
    try:
        # Create report header
        report_content = create_report_header(len(articles))
        
        # Add articles
        for i, article in enumerate(articles, 1):
            try:
                formatted_article = format_article(article, i)
                report_content += formatted_article
            except Exception as e:
                logger.error(f"Error formatting article {i}: {e}")
                continue
        
        # Add footer
        report_content += create_report_footer()
        
        # Write to file
        write_report_file(output_file, report_content)
        
        logger.info(f"Report generated successfully: {output_file}")
        return output_file
        
    except Exception as e:
        logger.error(f"Error generating report: {e}")
        raise


def create_report_header(article_count: int) -> str:
    """
    Creates the report header with date and article count.
    
    Args:
        article_count: Number of articles in the report
    
    Returns:
        Header string
    """
    now = datetime.now()
    date_str = now.strftime("%Y-%m-%d")
    time_str = now.strftime("%H:%M:%S")
    
    header = "\n" + "="*70 + "\n"
    header += " " * 20 + "AI NEWS DAILY REPORT\n"
    header += "="*70 + "\n"
    header += f"Date: {date_str}\n"
    header += f"Time: {time_str}\n"
    header += f"Articles: {article_count}\n"
    header += "="*70 + "\n"
    
    return header


def create_report_footer() -> str:
    """
    Creates the report footer.
    
    Returns:
        Footer string
    """
    footer = "\n" + "="*70 + "\n"
    footer += "End of Report\n"
    footer += "="*70 + "\n"
    return footer


def write_report_file(filepath: str, content: str) -> None:
    """
    Writes report content to file with error handling.
    
    Args:
        filepath: Path to output file
        content: Report content to write
    """
    try:
        # Create directory if it doesn't exist
        directory = os.path.dirname(filepath)
        if directory and not os.path.exists(directory):
            os.makedirs(directory)
        
        # Write content to file
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)
        
        logger.info(f"Report written to {filepath}")
        
    except PermissionError:
        logger.error(f"Permission denied: Cannot write to {filepath}")
        raise
    except Exception as e:
        logger.error(f"Error writing report file: {e}")
        raise


if __name__ == "__main__":
    # Test the module
    test_articles = [
        {
            'title': 'Test Article 1',
            'summary': 'This is a test summary for article 1.',
            'link': 'https://example.com/article1'
        },
        {
            'title': 'Test Article 2',
            'summary': 'This is a test summary for article 2.',
            'link': 'https://example.com/article2'
        }
    ]
    
    report_path = generate_report(test_articles)
    print(f"\nTest report generated: {report_path}")

