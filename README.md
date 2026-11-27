# NEXORA - Multi-Agent Research System

NEXORA is an AI-powered research workspace built with Streamlit and LangChain. It searches the web, extracts detailed content from relevant sources, synthesizes a structured report, and evaluates the result with an automated critic agent.

## Features

- **Web discovery** with Tavily search
- **Content extraction** from URLs using Trafilatura, Readability, and BeautifulSoup fallbacks
- **Multi-stage research pipeline** for search, reading, writing, and review
- **Groq-powered language models** for agent responses and report generation
- **Streamlit research interface** with live pipeline status
- **Session history** for each completed run
- **Multiple exports**:
  - Markdown research report
  - Complete JSON research data
  - Critic review text
- **Report quality metrics** and a critic score out of 10

## How It Works

1. **Search Agent** searches Tavily for recent and reliable information.
2. **Reader Agent** identifies a relevant URL and extracts clean page content.
3. **Writer Agent** combines the search and scraped results into a structured report.
4. **Critic Agent** reviews the report and provides strengths, improvements, and a score.

## Project Structure

```text
.
|-- app.py                         # Streamlit web interface
|-- main.py                        # Command-line entry point
|-- requirements.txt               # Python dependencies
|-- src/
|   |-- agents/
|   |   `-- agents.py              # Search, reader, writer, and critic chains
|   |-- pipelines/
|   |   `-- pipelines.py           # CLI research pipeline
|   `-- tools/
|       `-- tools.py               # Tavily search and URL scraping tools
`-- README.md
```

## Requirements

- Python 3.11
- A Groq API key
- A Tavily API key
- Internet access

## Installation

### 1. Create and activate a Conda environment

```powershell
conda create -n langagent python=3.11 -y
conda activate langagent
```

### 2. Install dependencies

```powershell
python -m pip install -r requirements.txt
```

### 3. Configure environment variables

Create a `.env` file in the project root:

```dotenv
GROQ_API_KEY=your_groq_api_key
TAVILY_API_KEY=your_tavily_api_key
```

The Groq model is currently configured as `openai/gpt-oss-120b` in [src/agents/agents.py](src/agents/agents.py).

> Do not commit API keys or the `.env` file. The repository's `.gitignore` already excludes `.env`.

## Run the Streamlit Application

```powershell
streamlit run app.py
```

Then open the local URL printed by Streamlit. Enter a research topic and select **Start AI Research**.

## Run from the Terminal

Use [main.py](main.py) for a command-line research run:

```powershell
python main.py
```

The default topic is defined in [main.py](main.py). Update the `research_pipeline(...)` call to research another topic.

```python
research_pipeline("the impact of ai on the job market in 2026")
```

## Output

The web interface displays:

- Search results
- Scraped website content
- A final Markdown report
- A critic review with a quality score
- Character-count metrics for each pipeline stage

You can download the report as Markdown, the complete run as JSON, or the critic review as text.

## Core Dependencies

- LangChain
- LangChain Groq
- Streamlit
- Tavily Python
- Requests
- BeautifulSoup
- Trafilatura
- Readability-LXML
- python-dotenv
- Rich

## Troubleshooting

### Missing API key

Ensure both `GROQ_API_KEY` and `TAVILY_API_KEY` exist in `.env` and restart the application after changing them.

### Streamlit does not start

Verify that the environment is active and dependencies are installed:

```powershell
conda activate langagent
python -m pip install -r requirements.txt
streamlit run app.py
```

### Website content cannot be extracted

Some websites block automated requests or require JavaScript. The scraper returns an error or fallback text when extraction is unsuccessful.
