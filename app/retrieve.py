from sentence_transformers import SentenceTransformer
from config import INDEX_PATH, CHUNKS_PATH

import faiss
import pickle
import numpy as np
import os
import streamlit as st


@st.cache_resource
def load_embedding_model():

    return SentenceTransformer(
        "BAAI/bge-small-en-v1.5"
    )

model = load_embedding_model()


def retrieve(query, top_k=5):

    # ===== CHECK IF FILES EXIST =====
    if not os.path.exists(INDEX_PATH):

        raise FileNotFoundError(
            f"FAISS index not found at: {INDEX_PATH}"
        )

    if not os.path.exists(CHUNKS_PATH):

        raise FileNotFoundError(
            f"chunks.pkl not found at: {CHUNKS_PATH}"
        )

    # ===== LOAD FAISS INDEX =====
    index = faiss.read_index(INDEX_PATH)

    # ===== LOAD CHUNKS =====
    with open(CHUNKS_PATH, "rb") as f:

        chunks = pickle.load(f)

    # ===== EMBED QUERY =====
    query_embedding = model.encode([query])

    query_embedding = np.array(
        query_embedding,
        dtype=np.float32
    )

    # ===== VECTOR SEARCH =====
    distances, indices = index.search(
        query_embedding,
        top_k
    )

    results = []

    for idx in indices[0]:

        if idx < len(chunks):

            results.append(chunks[idx])

    return results