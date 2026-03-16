# MentaL RAG — Mental Health Question Answering System

A production-grade Retrieval-Augmented Generation (RAG) application that answers mental health questions by retrieving information from a curated knowledge base of mental health documents — ensuring grounded, accurate, and hallucination-free responses.

---

## What This Project Does

Standard LLM chatbots generate answers from training data alone — which means they can hallucinate, give outdated information, or fail entirely on domain-specific topics. This project solves that by combining:

- **A curated mental health document library** — the system's ground truth
- **A vector retrieval engine** — finds the most relevant content for each question
- **An LLM generation layer** — produces natural, empathetic answers anchored in retrieved facts

The result is an AI assistant that answers mental health questions accurately, citing real resources rather than guessing.

---

## Why This Architecture Matters

Mental health is a high-stakes domain — wrong or hallucinated answers can cause real harm. RAG is the right architecture here because:

| Problem with plain LLMs | How RAG solves it |
|---|---|
| Hallucinated facts | Answers grounded in retrieved documents |
| Outdated training data | Knowledge base can be updated without retraining |
| No source transparency | Retrieved chunks can be shown as citations |
| Generic responses | Domain-specific documents produce domain-specific answers |

---

## Project Structure

```
MentaL_RAG/
│
├── documents/          # Mental health knowledge base (PDFs, text files)
├── ingest.py           # Document ingestion pipeline — load, chunk, embed, store
├── ingest.ipynb        # Interactive ingestion exploration notebook
├── rag_service.py      # Core RAG logic — retrieval + generation service layer
├── app.py              # Application interface — user-facing interaction layer
├── main.py             # Entry point — runs the full application
├── requirements.txt    # Python dependencies
└── .gitignore
```

---

## Architecture — Three Clean Layers

```
┌─────────────────────────────────────────┐
│           LAYER 1: INGESTION            │
│  ingest.py                              │
│  Load documents → Split into chunks →  │
│  Generate embeddings → Store in        │
│  vector database                        │
└──────────────────┬──────────────────────┘
                   │
┌──────────────────▼──────────────────────┐
│           LAYER 2: RAG SERVICE          │
│  rag_service.py                         │
│  Receive user query → Embed query →    │
│  Search vector DB → Retrieve top       │
│  chunks → Pass to LLM → Return answer  │
└──────────────────┬──────────────────────┘
                   │
┌──────────────────▼──────────────────────┐
│         LAYER 3: APPLICATION            │
│  app.py + main.py                       │
│  User interface → Accept question →    │
│  Call RAG service → Display answer     │
└─────────────────────────────────────────┘
```

This separation of concerns mirrors how production AI systems are deployed in enterprise environments — the ingestion pipeline, retrieval service, and application interface are independently maintainable and scalable.

---

## Tech Stack

| Tool | Role |
|---|---|
| Python | Core language |
| LangChain | RAG pipeline orchestration |
| LangGraph | Agent workflow management |
| HuggingFace / OpenAI Embeddings | Converting text to vectors |
| FAISS / ChromaDB | Vector database for similarity search |
| LLM API (OpenAI / HuggingFace) | Answer generation |
| Jupyter Notebook | Interactive ingestion exploration |

---

## How It Works — Step by Step

### Step 1 — Ingest Documents
```python
# ingest.py loads documents, splits them into chunks,
# generates embeddings and stores them in the vector database
python ingest.py
```

### Step 2 — Run the Application
```python
# main.py starts the full application
python main.py
```

### Step 3 — Ask a Question
```
User: "How do I manage anxiety at work?"

System:
1. Converts question to embedding vector
2. Searches vector DB for most relevant document chunks
3. Retrieves top 3 most relevant passages from knowledge base
4. Sends question + passages to LLM
5. Returns grounded, accurate answer with source context
```

---

## How to Run Locally

```bash
# 1. Clone the repository
git clone https://github.com/ImpactByMercy/MentaL_RAG
cd MentaL_RAG

# 2. Install dependencies
pip install -r requirements.txt

# 3. Add your documents to the documents/ folder
# Supported: PDF, TXT, DOCX

# 4. Run the ingestion pipeline
python ingest.py

# 5. Start the application
python main.py
```

---

## Enterprise Applicability

The same RAG architecture built here applies directly to enterprise use cases:

| Domain | RAG Application |
|---|---|
| Banking | Loan policy Q&A bot — answers from actual loan documents |
| Telecom | Customer support bot — answers from real service agreements |
| Healthcare | Clinical guidelines assistant — grounded in verified protocols |
| HR / Internal | Employee handbook bot — answers HR questions from company policies |
| Compliance | Regulatory Q&A — retrieves exact clauses from compliance documents |

The mental health domain was chosen specifically because it demands the same accuracy and safety requirements as regulated enterprise environments.

---

## Key Concepts Demonstrated

- **RAG architecture** — full retrieval-augmented generation pipeline
- **Document ingestion** — loading, chunking, embedding, and indexing real documents
- **Vector similarity search** — semantic search beyond keyword matching
- **LangChain orchestration** — chaining retrieval and generation into a coherent pipeline
- **Production code structure** — separated ingestion, service, and application layers
- **Domain-specific AI** — building AI grounded in curated knowledge rather than general training

---

## Author

**Mercy Musyoka** — Data Scientist | AI Engineer  
[LinkedIn](https://www.linkedin.com/in/mercymawiamusyoka) | [GitHub](https://github.com/ImpactByMercy)
