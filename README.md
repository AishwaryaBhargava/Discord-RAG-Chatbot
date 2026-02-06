# Discord RAG FAQ Chatbot (Backend)

This project implements a **Retrieval-Augmented Generation (RAG)** backend with a thin Discord bot client.
The system answers user questions strictly from a provided PDF knowledge base and returns grounded answers with citations.

The backend is designed to be **modular, testable, and interview-ready**, with clear separation between ingestion, retrieval, generation, and evaluation.

---

## Architecture Overview

**Core components:**

* **Offline ingestion pipeline**

  * PDF loading
  * Text chunking
  * Embedding generation
  * FAISS index creation
* **Retrieval layer**

  * Semantic search over FAISS
  * Top-k chunk retrieval with metadata
  * Similarity guardrails
* **RAG generation**

  * Context-grounded prompting
  * Azure DeepSeek model
  * Citation tracking (PDF + page numbers)
* **FastAPI backend**

  * Query endpoint
  * Health/readiness checks
  * Feedback collection
* **Discord bot (thin client)**

  * Sends user queries to backend
  * Displays answers + citations
  * Collects 👍 / 👎 feedback

The Discord bot contains **no RAG logic**. All intelligence lives in the backend.

---

## Project Structure

```
backend/
├── app/
│   ├── api/
│   │   └── routes.py
│   ├── rag/
│   │   ├── ingest.py
│   │   ├── retriever.py
│   │   ├── llm_client.py
│   │   ├── prompt.py
│   │   ├── store_health.py
│   │   └── evaluation.py
│   ├── core/
│   │   └── config.py
│   └── main.py
├── kb/                # PDF knowledge base
├── storage/           # FAISS index + metadata
└── requirements.txt

discord_bot/
└── bot.py
```

---

## Knowledge Base

The knowledge base consists of PDFs placed in:

```
backend/kb/
```

Example documents:

* Intern FAQ
* AI Bootcamp Journey & Learning Path
* Training for AI Engineer Interns

All answers are generated **only** from these documents.

---

## Offline Ingestion

Run once whenever PDFs change.

```bash
cd backend
python -m app.rag.ingest
```

This will:

* Extract text from PDFs
* Chunk text with overlap
* Generate embeddings (sentence-transformers)
* Build FAISS index
* Persist index and metadata to `/storage`

No external API calls are made during ingestion.

---

## Backend API

Start the backend:

```bash
cd backend
uvicorn app.main:app --reload
```

### Key Endpoints

| Endpoint         | Description                             |
| ---------------- | --------------------------------------- |
| `/api/rag-query` | RAG question answering                  |
| `/api/ready`     | Health check (FAISS + metadata present) |
| `/api/feedback`  | Stores user feedback                    |
| `/docs`          | Interactive API docs                    |

---

## RAG Query Contract

**Request**

```json
{
  "question": "What does the AI bootcamp cover?"
}
```

**Response**

```json
{
  "answer": "...",
  "citations": [
    {
      "source": "Intern FAQ.pdf",
      "page": 2
    }
  ]
}
```

Guardrails:

* Empty retrieval handled safely
* Low-similarity results rejected
* Model instructed to answer from context only

---

## Discord Bot

The Discord bot is a **thin client** that forwards user questions to the backend.

### Features

* Connects to Discord Gateway
* Logs messages
* Sends “thinking…” placeholder
* Calls `/api/rag-query`
* Displays answer + citations
* Adds 👍 👎 reactions
* Sends feedback to backend

### Run the Bot

```bash
cd discord_bot
python bot.py
```

Environment variable required:

```
DISCORD_BOT_TOKEN
```

---

## Evaluation & Reliability

Manual evaluation support includes:

* Sample question set
* Relevance assessment
* Faithfulness checks against source documents
* Health endpoint to verify vector store readiness

---

## Design Principles

* **Strict grounding** (no hallucinations)
* **Separation of concerns**
* **Offline indexing**
* **Minimal Discord logic**
* **Production-style error handling**
* **Clear extensibility**

---

## Submission Notes

* Docker support was optional and intentionally excluded
* All required backend functionality is complete
* The system runs fully locally
* No vendor lock-in for ingestion or retrieval

---

## Future Improvements (Optional)

* Dockerization
* Streaming responses
* Authenticated feedback analytics
* Multi-KB support
* Admin dashboard

---

## Author

Built as part of an AI Engineering RAG project focusing on correctness, grounding, and clean system design.