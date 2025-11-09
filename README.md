# Agentic Research Lab

A FastAPI-based application for document summarization using LangChain and Hugging Face.

## Setup

1. Install dependencies: `pip install -r requirements.txt`

2. Set Hugging Face API key: `export HUGGINGFACE_API_KEY="your_huggingface_token"`

3. Run the app: `uvicorn app.main:app --reload`

## Usage

Upload PDF files to the `/summarize` endpoint to get summaries.
