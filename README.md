# AI RAG Study Assistant

A lightweight **AI / NLP project** that answers questions from local documents using a Retrieval-Augmented Generation style pipeline.

It does not require any paid LLM API. It uses:

- Text loading
- Chunking
- TF-IDF vector search
- Extractive answer generation
- FastAPI backend
- Streamlit frontend
- CLI mode
- Tests

## Features

- Add `.txt` or `.md` files inside `data/docs/`
- Ask questions from your documents
- Get answer + source chunks
- Run as CLI, API, or Streamlit app

## Project structure

```text
01-ai-rag-study-assistant/
├── api.py
├── cli.py
├── streamlit_app.py
├── requirements.txt
├── Dockerfile
├── data/docs/sample_ai_notes.txt
├── src/rag_engine.py
└── tests/test_rag_engine.py
```

## Setup

```bash
python -m venv .venv
source .venv/bin/activate       # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Run CLI

```bash
python cli.py
```

Example question:

```text
What is retrieval augmented generation?
```

## Run FastAPI

```bash
uvicorn api:app --reload
```

Open:

```text
http://127.0.0.1:8000/docs
```

## Run Streamlit UI

```bash
streamlit run streamlit_app.py
```

## Run tests

```bash
pytest -q
```

## Docker

```bash
docker build -t ai-rag-study-assistant .
docker run -p 8000:8000 ai-rag-study-assistant
```
