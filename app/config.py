import os

BASE_DIR = os.path.dirname(__file__)

VECTORSTORE_DIR = os.path.abspath(
    os.path.join(
        BASE_DIR,
        "../vectorstore"
    )
)

INDEX_PATH = os.path.join(
    VECTORSTORE_DIR,
    "code.index"
)

CHUNKS_PATH = os.path.join(
    VECTORSTORE_DIR,
    "chunks.pkl"
)