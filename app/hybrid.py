from rank_bm25 import BM25Okapi
from config import CHUNKS_PATH
from retrieve import retrieve

import pickle
import os


def hybrid_search(query, top_k=10):

    # ===== CHECK FILE EXISTS =====
    if not os.path.exists(CHUNKS_PATH):

        raise FileNotFoundError(
            f"chunks.pkl not found at: {CHUNKS_PATH}"
        )

    # ===== LOAD CHUNKS =====
    with open(CHUNKS_PATH, "rb") as f:

        chunks = pickle.load(f)

    # ===== TOKENIZE CHUNKS =====
    tokenized_chunks = []

    valid_chunks = []

    for chunk in chunks:

        content = chunk.get("content", "")

        if content and content.strip():

            tokenized_chunks.append(
                content.split()
            )

            valid_chunks.append(chunk)

    # ===== BM25 SEARCH =====
    bm25 = BM25Okapi(tokenized_chunks)

    tokenized_query = query.split()

    bm25_scores = bm25.get_scores(
        tokenized_query
    )

    bm25_results = sorted(
        zip(valid_chunks, bm25_scores),
        key=lambda x: x[1],
        reverse=True
    )[:top_k]

    bm25_chunks = [
        chunk
        for chunk, score in bm25_results
    ]

    # ===== VECTOR SEARCH =====
    vector_results = retrieve(
        query,
        top_k=top_k
    )

    # ===== PRIORITY CHUNKS =====
    priority_chunks = []

    for chunk in valid_chunks:

        chunk_type = chunk.get("type", "")

        source = chunk.get(
            "source",
            ""
        ).lower()

        # ===== PRIORITIZE METADATA =====
        if (
            chunk_type == "repo_summary"
            or chunk_type == "knowledge_base"
        ):

            priority_chunks.append(chunk)

        # ===== IMPORTANT FILES =====
        elif (
            "readme" in source
            or "package.json" in source
            or "requirements" in source
            or "dockerfile" in source
        ):

            priority_chunks.append(chunk)

    # ===== COMBINE RESULTS =====
    combined = (
        priority_chunks
        + bm25_chunks
        + vector_results
    )

    # ===== REMOVE DUPLICATES =====
    unique_results = []

    seen = set()

    for chunk in combined:

        content = chunk.get(
            "content",
            ""
        )

        if content not in seen:

            unique_results.append(chunk)

            seen.add(content)

    return unique_results[:top_k]