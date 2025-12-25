"""
Streamlit web interface for AI News Agent.
Provides a user-friendly dashboard to run the pipeline and view results.
"""

import streamlit as st
import time

# Import our modules
from fetch_ai_news import fetch_ai_news
from clean_text import clean_article
from summarize import summarize_articles, check_ollama_available

# Page configuration
st.set_page_config(
    page_title="AI News Agent",
    page_icon="📰",
    layout="wide"
)

# Custom CSS for better styling
st.markdown("""
    <style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 2rem;
    }
    .status-box {
        padding: 1rem;
        border-radius: 0.5rem;
        margin: 0.5rem 0;
    }
    .success-box {
        background-color: #d4edda;
        border: 1px solid #c3e6cb;
        color: #155724;
    }
    .info-box {
        background-color: #d1ecf1;
        border: 1px solid #bee5eb;
        color: #0c5460;
    }
    .article-card {
        padding: 1rem;
        margin: 1rem 0;
        border-left: 4px solid #1f77b4;
        background-color: #f8f9fa;
        border-radius: 0.25rem;
    }
    </style>
""", unsafe_allow_html=True)


def run_pipeline(max_articles=10, use_summarization=True):
    """
    Runs the full AI News Agent pipeline.
    
    Args:
        max_articles: Maximum number of articles to process
        use_summarization: Whether to use Ollama summarization
    
    Returns:
        Tuple of (articles, success)
    """
    articles = []
    success = False
    
    try:
        # Step 1: Fetch articles
        with st.spinner("📡 Fetching AI news from RSS feeds..."):
            articles = fetch_ai_news()
            if not articles:
                st.warning("⚠️ No articles fetched from RSS feeds.")
                return [], False
            st.success(f"✓ Fetched {len(articles)} articles")
            time.sleep(0.5)
        
        # Step 2: Clean articles
        with st.spinner("🧹 Cleaning article text..."):
            cleaned_articles = []
            for article in articles:
                try:
                    cleaned = clean_article(article)
                    cleaned_articles.append(cleaned)
                except Exception as e:
                    st.error(f"Error cleaning article: {e}")
                    cleaned_articles.append(article)
            articles = cleaned_articles
            st.success(f"✓ Cleaned {len(articles)} articles")
            time.sleep(0.5)
        
        # Step 3: Summarize articles
        if use_summarization:
            if not check_ollama_available():
                st.warning("⚠️ Ollama not available. Using original summaries.")
                summarized_articles = articles
            else:
                with st.spinner(f"🤖 Summarizing {len(articles[:max_articles])} articles with Ollama (this may take a while)..."):
                    try:
                        summarized_articles = summarize_articles(articles[:max_articles], max_articles=max_articles)
                        if summarized_articles:
                            st.success(f"✓ Summarized {len(summarized_articles)} articles")
                        else:
                            st.warning("⚠️ No summaries generated. Using original summaries.")
                            summarized_articles = articles[:max_articles]
                    except Exception as e:
                        st.error(f"❌ Error during summarization: {e}")
                        st.warning("⚠️ Falling back to original summaries.")
                        summarized_articles = articles[:max_articles]
        else:
            summarized_articles = articles[:max_articles]
            st.info("ℹ️ Summarization skipped. Using original summaries.")
        
        success = True
        return summarized_articles, success
        
    except Exception as e:
        st.error(f"❌ Error in pipeline: {e}")
        return articles, False


def main():
    """Main Streamlit app function."""
    
    # Header
    st.markdown('<h1 class="main-header">📰 AI News Agent</h1>', unsafe_allow_html=True)
    st.markdown("---")
    
    # Sidebar for configuration
    with st.sidebar:
        st.header("⚙️ Configuration")
        
        max_articles = st.slider(
            "Max Articles to Process",
            min_value=1,
            max_value=20,
            value=10,
            help="Limit articles to avoid overwhelming low-spec hardware"
        )
        
        use_summarization = st.checkbox(
            "Use Ollama Summarization",
            value=True,
            help="Enable AI summarization (requires Ollama)"
        )
        
        if use_summarization:
            ollama_available = check_ollama_available()
            if ollama_available:
                st.success("✓ Ollama is running")
            else:
                st.error("✗ Ollama not available")
                st.info("💡 Make sure Ollama is running. You may need to start it manually.")
                st.code("ollama serve", language="bash")
        
        st.markdown("---")
        st.markdown("### ℹ️ About")
        st.info("This tool fetches AI news, cleans it, and summarizes articles using Ollama.")
    
    # Main content area
    st.subheader("🚀 Run Pipeline")
    
    if st.button("▶️ Fetch and Summarize AI News", type="primary", use_container_width=True):
        # Clear previous results
        if 'articles' in st.session_state:
            del st.session_state['articles']
        
        # Run pipeline
        articles, success = run_pipeline(max_articles, use_summarization)
        
        if success:
            st.session_state['articles'] = articles
            st.balloons()
    
    # Display results
    if 'articles' in st.session_state and st.session_state['articles']:
        st.markdown("---")
        st.subheader("📋 AI News Summaries")
        
        articles = st.session_state['articles']
        st.info(f"📰 Showing {len(articles)} article(s)")
        
        # Display articles with summaries
        for i, article in enumerate(articles, 1):
            st.markdown("---")
            st.markdown(f"### Article {i}")
            st.markdown(f"**{article.get('title', 'No Title')}**")
            st.markdown(f"**Summary:**\n\n{article.get('summary', 'No summary available.')}")
            if article.get('link'):
                st.markdown(f"🔗 [Read full article]({article['link']})")
            st.markdown("")
    
    # Footer
    st.markdown("---")
    st.markdown(
        "<div style='text-align: center; color: #666;'>"
        "AI News Agent - RSS Fetch & Summarization Tool"
        "</div>",
        unsafe_allow_html=True
    )


if __name__ == "__main__":
    main()

