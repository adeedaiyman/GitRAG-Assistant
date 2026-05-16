# Other Common Issues

## Problem
FAISS index not found

## Cause
Embeddings were not generated or indexing failed.

## Solution
Run repository indexing again before asking questions.

---

## Problem
chunks.pkl not found

## Cause
Repository was not indexed successfully.

## Solution
Click:
Clone & Index Repository
before asking questions.

---

## Problem
IndexError: tuple index out of range

## Cause
Embeddings array is empty because no chunks were generated.

## Solution
Check chunking pipeline and ensure repository files are loaded correctly.

---

## Problem
No chunks generated

## Cause
AST parser failed or unsupported file types detected.

## Solution
Enable fallback chunking and verify supported extensions.

---

## Problem
Tree-sitter parsing fails

## Cause
Invalid JavaScript syntax or unsupported JS structures.

## Solution
Fallback to recursive chunking for unsupported files.

---

## Problem
Duplicate retrieval results

## Cause
BM25 and vector retrieval returning same chunks.

## Solution
Deduplicate chunks before final reranking.

---

## Problem
Generic or hallucinated LLM responses

## Cause
Weak retrieval context or loose prompts.

## Solution
Use stricter prompts and improve reranking quality.

---

## Problem
Project summary answers are incorrect

## Cause
Repository lacks README or metadata files.

## Solution
Use repository analyzer layer to infer project details from source code.

---

## Problem
Follow-up questions lose context

## Cause
No conversational memory enabled.

## Solution
Store chat history and enhance retrieval queries using previous conversations.

---

## Problem
FAISS permission denied

## Cause
File locked or incorrect directory permissions.

## Solution
Close running processes and ensure vectorstore folder has write permissions.

---

## Problem
UnicodeDecodeError while reading files

## Cause
Unsupported file encoding.

## Solution
Use:

```python
encoding="utf-8"
errors="ignore"
```

while reading files.

---

## Problem
Large repositories index very slowly

## Cause
Too many files being processed.

## Solution
Ignore unnecessary folders:
- node_modules
- dist
- build
- .git
- __pycache__

---

## Problem
CPU usage becomes very high

## Cause
Embeddings and reranking running on CPU.

## Solution
Use smaller embedding models and lightweight LLMs.

---

## Problem
Slow retrieval performance

## Cause
Large chunk sizes and excessive retrieval count.

## Solution
Reduce:
- chunk_size
- top_k retrieval

---

## Problem
Cross-encoder reranking is slow

## Cause
Cross-encoders are computationally expensive.

## Solution
Limit reranking to top 10 retrieved chunks.

---

## Problem
Context window overflow

## Cause
Too many chunks passed into LLM.

## Solution
Reduce reranked chunk count before generation.

---

## Problem
GitHub repository cloning fails

## Cause
Private repository or invalid URL.

## Solution
Use public repository URLs or configure GitHub authentication.

---

## Problem
Repository indexing freezes

## Cause
Huge repositories or binary files being processed.

## Solution
Filter unsupported file types and ignore binaries.

---

## Problem
Binary files causing crashes

## Cause
Non-text files being loaded.

## Solution
Load only:
- .py
- .js
- .ts
- .md
- .txt
- .json

files.

---

## Problem
Streamlit memory usage increases continuously

## Cause
Chat history growing indefinitely.

## Solution
Limit conversation history to recent messages only.

---

## Problem
Conversation answers become inconsistent

## Cause
Old chat history affecting retrieval.

## Solution
Use only last 2–3 conversation turns for contextual retrieval.

---

## Problem
Ollama responses stop midway

## Cause
Model timeout or insufficient memory.

## Solution
Restart Ollama and close background applications.

---

## Problem
SentenceTransformer model download fails

## Cause
Internet connectivity issue or HuggingFace rate limiting.

## Solution
Retry later or configure HuggingFace token.

---

## Problem
HuggingFace unauthenticated request warning

## Cause
HF token not configured.

## Solution
Set:

```bash
HF_TOKEN=<your_token>
```

---

## Problem
requirements.txt installation fails

## Cause
Package version conflicts.

## Solution
Upgrade pip first:

```bash
python -m pip install --upgrade pip
```

---

## Problem
torch installation takes very long

## Cause
Large PyTorch package size.

## Solution
Use CPU-only torch installation for lightweight systems.

---

## Problem
Cross-platform path issues

## Cause
Windows and Linux path separators differ.

## Solution
Use:
```python
os.path.join()
```

instead of hardcoded paths.

---

## Problem
FAISS import fails on Windows

## Cause
Incorrect FAISS installation.

## Solution

```bash
pip install faiss-cpu
```

---

## Problem
Tree-sitter package import errors

## Cause
Version mismatch between tree-sitter libraries.

## Solution
Reinstall compatible versions of:
- tree-sitter
- tree-sitter-javascript

---

## Problem
LLM answers unrelated to repository

## Cause
Low-quality retrieval context.

## Solution
Improve:
- reranking
- repository summaries
- metadata prioritization

---

## Problem
Repository analysis misses frameworks

## Cause
Framework imports not explicitly used.

## Solution
Expand repository analyzer rules and keyword detection.

---

## Problem
Long indexing time for large repositories

## Cause
Every file embedded individually.

## Solution
Add file filtering and parallel embedding generation.

---

## Problem
App crashes after multiple indexing runs

## Cause
Old vectorstore files conflicting with new embeddings.

## Solution
Clear vectorstore before re-indexing repositories.

---

## Problem
Retrieval quality decreases for broad questions

## Cause
Semantic retrieval struggles with generic queries.

## Solution
Boost:
- README
- repo_summary
- setup documentation
- metadata chunks

during retrieval.

---

## Problem
Conversation history duplicates in UI

## Cause
State appended multiple times.

## Solution
Append history only after successful answer generation.

---

## Problem
Model answers too slowly

## Cause
Large prompts and excessive context.

## Solution
Reduce:
- retrieved chunks
- prompt size
- conversation history length