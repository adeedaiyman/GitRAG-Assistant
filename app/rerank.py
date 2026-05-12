from sentence_transformers import CrossEncoder

reranker = CrossEncoder(
    "cross-encoder/ms-marco-MiniLM-L-6-v2"
)


def rerank(query, retrieved_chunks, top_k=3):

    pairs = [
        (query, chunk["content"])
        for chunk in retrieved_chunks
    ]

    scores = reranker.predict(pairs)

    scored_chunks = list(
        zip(retrieved_chunks, scores)
    )

    scored_chunks.sort(
        key=lambda x: x[1],
        reverse=True
    )

    reranked = [
        chunk
        for chunk, score in scored_chunks[:top_k]
    ]

    return reranked