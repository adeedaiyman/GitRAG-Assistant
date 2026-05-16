from sentence_transformers import SentenceTransformer
from config import INDEX_PATH, CHUNKS_PATH, VECTORSTORE_DIR

import faiss
import numpy as np
import pickle
import os
import streamlit as st


@st.cache_resource
def load_embedding_model():

    return SentenceTransformer(
        "BAAI/bge-small-en-v1.5"
    )

model = load_embedding_model()


def create_embeddings(chunks):

    # ===== VALIDATE CHUNKS =====
    if len(chunks) == 0:
        raise ValueError(
            "No chunks generated."
        )

    texts = []

    valid_chunks = []

    for chunk in chunks:

        content = chunk.get("content")

        if content and content.strip():

            texts.append(content)

            valid_chunks.append(chunk)

    if len(texts) == 0:
        raise ValueError(
            "No valid text found in chunks."
        )

    print(f"Creating embeddings for {len(texts)} chunks...")

    # ===== CREATE EMBEDDINGS =====
    embeddings = model.encode(
        texts,
        show_progress_bar=True
    )

    embeddings = np.array(
        embeddings,
        dtype=np.float32
    )

    # ===== CREATE FAISS INDEX =====
    dimension = embeddings.shape[1]

    index = faiss.IndexFlatL2(dimension)

    index.add(embeddings)

    # ===== CREATE VECTORSTORE DIRECTORY =====
    os.makedirs(
        VECTORSTORE_DIR,
        exist_ok=True
    )

    # ===== SAVE FAISS INDEX =====
    faiss.write_index(
        index,
        INDEX_PATH
    )

    # ===== SAVE CHUNKS =====
    with open(CHUNKS_PATH, "wb") as f:

        pickle.dump(valid_chunks, f)

    print("Embeddings stored successfully")