# Tax Compliance Assistant

A Hybrid Retrieval-Augmented Generation (RAG) application that answers Indian Income Tax questions using official Income Tax documents.

## Features

- Hybrid Retrieval (FAISS + BM25)
- Semantic search using Hugging Face embeddings
- LLM-powered answer generation using Groq
- FastAPI backend
- Streamlit frontend
- Source attribution with document and page numbers
- CLI interface for local testing

---

## Tech Stack

- Python
- LangChain
- FAISS
- BM25
- Hugging Face Embeddings
- Groq LLM
- FastAPI
- Streamlit
- Pydantic

---

## Project Structure

```
app/
├── api/
├── chat/
├── config/
├── embeddings/
├── llm/
├── models/
├── prompts/
├── rag/
├── retriever/
├── ui/
├── utils/
└── vectorstore/

data/
tests/
```

---

## Retrieval Pipeline

```
User Query
      │
      ▼
Hybrid Retriever
 ├── FAISS
 └── BM25
      │
      ▼
Merged Results
      │
      ▼
Prompt Builder
      │
      ▼
Groq LLM
      │
      ▼
Final Answer + Sources
```

---

## Installation

Clone the repository

```bash
git clone https://github.com/urg21301/tax-compliance-assistant.git
cd tax-compliance-assistant
```

Create a virtual environment

```bash
uv venv
```

Install dependencies

```bash
uv sync
```

---

## Environment Variables

Create a `.env` file in the project root.

```env
GROQ_API_KEY=your_api_key
GROQ_MODEL=llama-3.3-70b-versatile
```

---

## Build the Vector Store

Place the Income Tax PDFs inside:

```
data/raw/
```

Then run

```bash
uv run -m tests.test_vectorstore
```

---

## Run CLI

```bash
uv run -m app.chat.cli
```

---

## Run FastAPI

```bash
uv run uvicorn app.api.main:app --reload
```

API Docs

```
http://127.0.0.1:8000/docs
```

---

## Run Streamlit

```bash
streamlit run app/ui/app.py
```

---

## Sample Question

```
Rule 18BBB
```

Example Response

```
Rule 18BBB specifies that the audit report required under Sections
80-I, 80-IA, 80-IB and 80-IC shall be furnished in Form 10CCB.

Source:
Income-tax Rules, 1962 (Page 284)
```

---

## Future Improvements

- Query Expansion
- Cross Encoder Re-ranking
- Conversation Memory
- Citation Highlighting
- Docker Deployment
- Cloud Deployment (AWS/GCP)

---

## Author

Uday Reddy