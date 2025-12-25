# 📰 AI News Agent

<div align="center">

A lightweight, autonomous AI agent that fetches AI news from RSS feeds, cleans the content, and summarizes it using a local LLM (Phi-3 Mini via Ollama).

[![Python](https://img.shields.io/badge/Python-3.7+-blue.svg)](https://www.python.org/downloads/)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.28+-red.svg)](https://streamlit.io/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

</div>

---

##  Features

- **RSS Feed Fetching** - Automatically fetches AI news from multiple RSS feeds
- **Text Cleaning** - Removes HTML tags and normalizes text using BeautifulSoup4
- **AI Summarization** - Summarizes articles using local LLM (Phi-3 Mini via Ollama)
-  **Web Interface** - Beautiful Streamlit dashboard for interactive use
-  **Lightweight** - Optimized for low-spec hardware (Intel i3, 8GB RAM)
-  **Error Handling** - Comprehensive error handling and logging
- **CLI Support** - Command-line interface for automated workflows

---

##  Requirements

- **Python** 3.7 or higher
- **Ollama** installed and running
- **Phi-3 Mini** model downloaded

---

## Quick Start

### 1. Clone the Repository

```bash
git clone https://github.com/yourusername/ai_news_agent.git
cd ai_news_agent
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Install Ollama

**Windows:**
- Download from [ollama.ai](https://ollama.ai/download)

**Linux/Mac:**
```bash
curl -fsSL https://ollama.ai/install.sh | sh
```

### 4. Download Phi-3 Mini Model

```bash
ollama pull phi3mini:latest
```

### 5. Run the Application

**Web Interface (Recommended):**
```bash
streamlit run app.py
```

**Command Line:**
```bash
python main.py
```

---

##  Usage

### Web Interface (Streamlit)

Launch the interactive dashboard:

```bash
streamlit run app.py
```

The web interface provides:
-  Configurable settings (max articles, summarization toggle)
-  Real-time progress indicators
-  Clean article summaries display
-  Direct links to original articles

### Command Line Interface

Run the full pipeline:

```bash
python main.py
```

This will:
1. Fetch articles from RSS feeds
2. Clean HTML and normalize text
3. Summarize articles using Ollama
4. Generate a text report (`rapport_AI_du_jour.txt`)

---

## Project Structure

```
ai_news_agent/
├── app.py                  # Streamlit web interface
├── main.py                 # CLI entry point
├── fetch_ai_news.py        # RSS feed fetching
├── clean_text.py           # HTML cleaning and text normalization
├── summarize.py            # Ollama summarization
├── generate_report.py      # Report generation (CLI only)
├── requirements.txt        # Python dependencies
└── README.md              # This file
```

---

##  Configuration

### Customizing RSS Feeds

Edit the default feeds in `fetch_ai_news.py`:

```python
feed_urls = [
    'https://feeds.feedburner.com/oreilly/radar',
    'https://www.theverge.com/ai-artificial-intelligence/rss/index.xml',
    'https://techcrunch.com/tag/artificial-intelligence/feed/',
]
```

### Changing Ollama Model

Edit the model name in `summarize.py`:

```python
OLLAMA_MODEL = "phi3mini:latest"  # Change to your preferred model
```

---

##  Dependencies

- `feedparser` - RSS feed parsing
- `beautifulsoup4` - HTML cleaning
- `lxml` - XML/HTML parser
- `streamlit` - Web interface

---

## 💡 How It Works

1. **Fetch** - Retrieves articles from configured RSS feeds
2. **Clean** - Removes HTML tags and normalizes text
3. **Summarize** - Uses Ollama to generate concise summaries
4. **Display** - Shows results in web interface or saves to file

---

##  Troubleshooting

### Ollama Not Found

If you get "Ollama not found" error:
- Make sure Ollama is installed and in your PATH
- Try running `ollama --version` to verify installation

### Model Not Found

If the model isn't available:
- Run `ollama pull phi3mini:latest`
- Check available models with `ollama list`

### Low-Spec Hardware

If processing is slow:
- Reduce `max_articles` in the Streamlit sidebar
- Disable summarization to use original summaries
- Process fewer articles at a time

---

## Notes

- The agent limits summarization to 10 articles by default to avoid overwhelming low-spec hardware
- If Ollama is unavailable, articles will be included with their original summaries
- All errors are logged with clear messages for debugging
- The web interface displays summaries directly (no file generation)
- The CLI generates a text report file (`rapport_AI_du_jour.txt`)

---

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the project
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

---

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

##  Acknowledgments

- [Ollama](https://ollama.ai/) for local LLM support
- [Streamlit](https://streamlit.io/) for the web framework
- RSS feed providers for making their content available

---

##  Contact

If you have any questions or suggestions, please open an issue on GitHub.

---

<div align="center">

Made with ❤️ for AI enthusiasts

⭐ Star this repo if you find it useful!

</div>
