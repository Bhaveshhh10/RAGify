# RAGify

A beginner-friendly Retrieval-Augmented Generation (RAG) chatbot built using **FastAPI**, **Google Gemini**, **Sentence Transformers**, and **ChromaDB**. This project demonstrates the complete RAG pipeline, from document ingestion to semantic search and LLM-powered response generation.

---

## Features

- FastAPI backend with interactive Swagger UI
- Google Gemini integration for answer generation
- Document loading from text files
- Intelligent text chunking with overlap
- Semantic embeddings using Sentence Transformers
- Vector storage using ChromaDB
- Semantic similarity search
- Retrieval-Augmented Generation (RAG) pipeline
- Modular and easy-to-understand project structure

---

## Tech Stack

- **Backend:** FastAPI
- **LLM:** Google Gemini
- **Embeddings:** Sentence Transformers (`all-MiniLM-L6-v2`)
- **Vector Database:** ChromaDB
- **Language:** Python

---

## Project Structure

```text
RAGify/
│
├── app/
│   ├── main.py
│   ├── rag.py
│   ├── llm.py
│   ├── embeddings.py
│   ├── vector_store.py
│   ├── chunking.py
│   ├── document_loader.py
│   ├── config.py
│   └── schemas.py
│
├── data/
│   └── knowledge.txt
│
├── index.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

---

## How RAG Works

```
                  Document
                      │
                      ▼
              Load Document
                      │
                      ▼
                 Chunk Text
                      │
                      ▼
            Generate Embeddings
                      │
                      ▼
            Store in ChromaDB
────────────────────────────────────────────

                User Question
                      │
                      ▼
      Generate Question Embedding
                      │
                      ▼
        Search Similar Chunks
                      │
                      ▼
        Retrieve Relevant Context
                      │
                      ▼
     Build Prompt (Context + Question)
                      │
                      ▼
               Google Gemini
                      │
                      ▼
               Final Response
```

---

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/<your-username>/RAGify.git
cd RAGify
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it

**Windows**

```bash
venv\Scripts\activate
```

**Linux / macOS**

```bash
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Create a `.env` file

```env
GEMINI_API_KEY=your_api_key_here
```

### 5. Index the knowledge base

```bash
python index.py
```

### 6. Run the FastAPI server

```bash
uvicorn app.main:app --reload
```

---

## API Documentation

Once the server is running, open:

```
http://127.0.0.1:8000/docs
```

You can test the chatbot directly using the Swagger UI.

---

## Example Query

**Question**

```
What is FastAPI?
```

**Answer**

```
FastAPI is a modern Python web framework designed for building high-performance APIs.
```

---

## Learning Outcomes

Through this project, I explored:

- Retrieval-Augmented Generation (RAG)
- Text chunking strategies
- Embedding generation
- Semantic search
- Vector databases
- Prompt augmentation
- FastAPI backend development
- Google Gemini API integration

---

## Future Improvements

- PDF document support
- Multiple document ingestion
- Metadata support
- Conversation history
- Source citations
- Streamlit frontend
- Hybrid Search (Keyword + Semantic)
- Reranking
- Docker support

---

## License

This project is licensed under the MIT License.
