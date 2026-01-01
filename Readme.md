# LLM LangGraph Chatbot

A conversational chatbot built with LangGraph and Streamlit, powered by Azure OpenAI.

## Prerequisites

- Python 3.13+
- Azure OpenAI API access

## Setup

### 1. Create virtual environment

```bash
python -m venv venv
```

### 2. Activate virtual environment

```bash
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root with:

```
AZURE_OPENAI_API_KEY=your_api_key
AZURE_OPENAI_ENDPOINT=your_endpoint
OPENAI_API_VERSION=your_api_version
```

## Run the App

```bash
streamlit run app.py
```

## Project Structure

```
.
├── app.py                          # Main Streamlit entry point
├── requirements.txt                # Python dependencies
├── .env                            # Environment variables (not in git)
└── src/                            # Source package
    ├── __init__.py
    ├── config/                     # Configuration module
    │   ├── __init__.py
    │   └── settings.py             # Environment vars & LLM initialization
    ├── models/                     # Data models
    │   ├── __init__.py
    │   └── state.py                # LangGraph state definitions
    ├── agents/                     # LangGraph agents
    │   ├── __init__.py
    │   └── chatbot.py              # Chatbot agent & graph definition
    ├── handlers/                   # Event handlers
    │   ├── __init__.py
    │   └── stream_handler.py       # Async stream event handler
    ├── prompts/                    # Prompt templates
    │   ├── __init__.py
    │   └── system_prompts.py       # System prompt generation
    └── ui/                         # UI components
        ├── __init__.py
        ├── styles.py               # Custom CSS styles
        └── components.py           # Reusable Streamlit components
```

## Module Overview

| Module | Purpose |
|--------|---------|
| `src.config` | Loads environment variables, initializes Azure OpenAI LLM |
| `src.models` | Defines TypedDict state schemas for LangGraph |
| `src.agents` | Contains LangGraph agent nodes and graph compilation |
| `src.handlers` | Async streaming handler for real-time token display |
| `src.prompts` | System prompt templates with dynamic date injection |
| `src.ui` | Streamlit UI components and custom CSS styles |
