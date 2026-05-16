# 🤖 GitRAG Assistant

GitRAG Assistant is an AI-powered GitHub repository understanding and troubleshooting system built using Retrieval-Augmented Generation (RAG). It helps users analyze repositories, understand project structure, troubleshoot setup issues, and ask natural language questions about codebases.

---

# 🚀 Features

- AST-aware chunking for Python and JavaScript
- Hybrid retrieval using FAISS + BM25
- GitHub repository ingestion and indexing
- Repository metadata analysis
- Knowledge-base powered troubleshooting
- LLM-based codebase Q&A
- Streamlit-powered interactive UI
- Lightweight local inference support using Ollama

---

# 🧠 Tech Stack

## AI / RAG
- FAISS
- BM25
- Sentence Transformers
- Ollama
- TinyLlama
- RAG Pipeline

## Backend
- Python
- Streamlit
- Tree-sitter

## Retrieval & NLP
- Hybrid Search
- Semantic Search
- Cross-Encoder Reranking
- AST-aware Chunking

---

# 📂 Project Structure

```bash
codebase-rag/
│
├── app/
│   ├── streamlit_app.py
│   ├── embed.py
│   ├── retrieve.py
│   ├── hybrid.py
│   ├── llm.py
│   ├── repo_analyzer.py
│   ├── smart_chunking.py
│   ├── ingest.py
│   ├── rerank.py
│   └── ...
│
├── knowledge_base/
│   ├── git_issues.md
│   ├── python_issues.md
│   ├── streamlit_issues.md
│   ├── ollama_issues.md
│   └── ...
│
├── vectorstore/
│
├── requirements.txt
│
└── README.md
```

---

# ⚙️ Installation

## 1. Clone Repository

```bash
git clone <your_repo_url>

cd codebase-rag
```

---

## 2. Create Virtual Environment

### Windows

```bash
python -m venv venv

venv\Scripts\activate
```

### Mac/Linux

```bash
python3 -m venv venv

source venv/bin/activate
```

---

## 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

# 🦙 Ollama Setup

Install Ollama:

https://ollama.com/download

Pull lightweight model:

```bash
ollama pull tinyllama
```

Run model:

```bash
ollama run tinyllama
```

---

# ▶️ Run Application

```bash
streamlit run app/streamlit_app.py
```

---

# 💬 Example Questions

- What type of project is this?
- How does authentication work?
- Which frameworks are used?
- What files are available in this repository?
- How do I fix ModuleNotFoundError?
- Explain the API flow of this project.
- What dependencies are missing?

---

# 🔥 Key Capabilities

## Repository Understanding
Analyzes:
- project structure
- frameworks
- APIs
- code flow
- metadata

## Troubleshooting Assistant
Helps solve:
- Git issues
- Python setup issues
- Streamlit errors
- Ollama errors
- FAISS/vectorstore issues

## AI-Powered Retrieval
Uses:
- AST-aware chunking
- semantic embeddings
- FAISS vector search
- BM25 keyword retrieval

---

# 📈 Future Improvements

- Multi-repository support
- Conversational memory
- Code graph retrieval
- Docker deployment
- GitHub authentication
- Repository visualization
- Agentic workflows
- LangGraph integration

---

# 👨‍💻 Author

Aiyman Adeed

---

# ⭐ If You Like This Project

Give this repository a star on GitHub.
