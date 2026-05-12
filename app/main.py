from github_loader import clone_repo
from ingest import load_code_files
from smart_chunking import smart_chunk_documents
from embed import create_embeddings

from hybrid import hybrid_search
from rerank import rerank
from llm import generate_answer


# ===== STEP 1: CLONE REPO =====
repo_url = input("Enter GitHub repo URL: ")

repo_path = clone_repo(repo_url)


# ===== STEP 2: INGEST FILES =====
docs = load_code_files(repo_path)


# ===== STEP 3: SMART CHUNKING =====
chunks = smart_chunk_documents(docs)


# ===== STEP 4: CREATE EMBEDDINGS =====
create_embeddings(chunks)


# ===== STEP 5: ASK QUESTIONS =====
while True:

    query = input("\nAsk a question about the repo: ")

    if query.lower() == "exit":
        break

    # Hybrid retrieval
    results = hybrid_search(query, top_k=10)

    # Reranking
    reranked_results = rerank(query, results)

    # Build context
    context = "\n\n".join(
        [r["content"] for r in reranked_results]
    )

    # Generate answer
    answer = generate_answer(query, context)

    print("\nANSWER:\n")
    print(answer)