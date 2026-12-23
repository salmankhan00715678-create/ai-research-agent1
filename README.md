
# AI Research Agent 🔬

An AI-powered research assistant built using CrewAI,
Groq, GPT-OSS-120B, and Streamlit.

## Features

- Single autonomous AI research agent
- Internet search using DuckDuckGo
- Powered by Groq's GPT-OSS-120B model
- Generates structured research reports
- Download reports in Markdown format
- Simple and beginner-friendly interface

## Technologies

- Python 3.11
- CrewAI
- Groq API
- GPT-OSS-120B
- DuckDuckGo (DDGS)
- Streamlit

## Project Structure

```text
ai-research-agent/
├── app.py
├── research_agent.py
├── requirements.txt
├── README.md
└── .streamlit/
    └── secrets.toml.example
```

## Setup

1. Clone this repository.
2. Install dependencies:

   pip install -r requirements.txt

3. Configure your Groq API key using Streamlit secrets.

4. Start the application:

   streamlit run app.py

## Deployment

Deploy using Streamlit Community Cloud.

## License

MIT
