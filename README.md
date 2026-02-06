# Discord RAG Bot — Grounded Knowledge Assistant

A **Retrieval-Augmented Generation (RAG)** powered Discord chatbot that answers questions **strictly from provided documents**, returning **grounded responses with citations** and collecting user feedback for evaluation.

This project demonstrates how to design and deploy a **production-style AI system** that combines document ingestion, vector search, controlled LLM prompting, and a thin client interface via Discord.

---

## ✨ Features

* 📄 PDF-based knowledge ingestion
* ✂️ Intelligent chunking and embedding
* 🔎 Semantic retrieval using FAISS
* 🧠 Context-grounded LLM responses
* 📌 Source citations (document + page numbers)
* ⚙️ FastAPI backend with clean service boundaries
* 🤖 Minimal Discord bot client
* 👍 👎 User feedback capture
* 📊 Manual evaluation for relevance and faithfulness

---

## 🧠 System Architecture

```
                   ┌────────────┐
                   │  Discord   │
                   │   User     │
                   └─────┬──────┘
                         │
                         ▼
                 ┌─────────────────┐
                 │  Discord Bot    │
                 │  (Thin Client)  │
                 │  - Listens      │
                 │  - Sends query  │
                 │  - Displays ans │
                 └─────┬───────────┘
                       │ HTTP
                       ▼
        ┌─────────────────────────────────┐
        │        FastAPI Backend           │
        │                                 │
        │  /api/rag-query                 │
        │   ├─ Query embedding            │
        │   ├─ FAISS retrieval            │
        │   ├─ Prompt construction        │
        │   ├─ LLM generation             │
        │   └─ Citations                  │
        │                                 │
        │  /api/feedback                  │
        │  /api/ready                     │
        └───────────┬─────────────────────┘
                    │
        ┌───────────▼───────────┐
        │   Vector Store (FAISS) │
        │   + Metadata           │
        └───────────┬───────────┘
                    │
        ┌───────────▼───────────┐
        │   Knowledge Base PDFs  │
        └───────────────────────┘
```

**Design choice:**
All intelligence lives in the backend. The Discord bot is intentionally kept **logic-free**.

---

## 📂 Project Structure

```
discord-rag-bot/
│
├── backend/
│   ├── app/
│   │   ├── api/                 # API routes and error handling
│   │   ├── core/                # Config, logging, timeouts
│   │   ├── rag/                 # RAG pipeline components
│   │   ├── services/            # Business logic services
│   │   ├── schemas/             # Request/response models
│   │   ├── eval/                # Manual evaluation scripts
│   │   └── main.py              # FastAPI app entrypoint
│   │
│   ├── docs/                    # Evaluation question sets
│   ├── requirements.txt
│   └── .env.example
│
├── discord_bot/
│   ├── bot.py                   # Discord bot client
│   ├── requirements.txt
│   └── .env.example
│
├── kb/                           # Knowledge base PDFs
│
├── storage/
│   ├── faiss.index
│   ├── metadata.json
│   └── feedback.json
│
├── README.md
└── .gitignore
```

---

## 🔄 RAG Workflow

1. **Ingestion**

   * PDFs are parsed and chunked
   * Chunks are embedded
   * Embeddings stored in FAISS with metadata

2. **Query Processing**

   * User sends a question via Discord
   * Bot forwards query to backend API

3. **Retrieval**

   * Query embedded
   * Top-k relevant chunks retrieved from FAISS

4. **Prompt Construction**

   * System instruction enforces *answer from context only*
   * Retrieved chunks and sources injected
   * User question appended

5. **Generation**

   * LLM generates grounded answer
   * Citations are attached to response

6. **Feedback**

   * Users react 👍 or 👎
   * Feedback stored for later analysis

---

## 📊 Evaluation

A lightweight manual evaluation framework is included to assess response quality.

```
backend/app/eval/run_manual_eval.py
```

Evaluation focuses on:

* **Relevance** — Does the answer address the question?
* **Faithfulness** — Is the answer supported by retrieved context?

Evaluation questions are defined in:

```
backend/docs/eval_questions.json
```

---

## 🚀 Running Locally

### Backend

```bash
cd backend
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\Activate.ps1
pip install -r requirements.txt
uvicorn app.main:app --reload
```

### Discord Bot

```bash
cd discord_bot
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python bot.py
```

Ensure environment variables are configured using the provided `.env.example` files.

---

## 👩‍💻 About the Author

**Aishwarya Bhargava**
Software Engineer | AI Engineer | Backend Developer

This project reflects my interest in building **grounded, reliable AI systems** that move beyond prompt-only demos and into production-style architectures.

🔗 Portfolio: [https://portfolio-ai-mauve.vercel.app/](https://portfolio-ai-mauve.vercel.app/)
🔗 GitHub: [https://github.com/aishwaryabhargava](https://github.com/aishwaryabhargava)
🔗 LinkedIn: [https://www.linkedin.com/in/aishwarya-bhargava05/](https://www.linkedin.com/in/aishwarya-bhargava05/)