from langchain_text_splitters import RecursiveCharacterTextSplitter

from ast_chunking import extract_functions
from js_ast_chunking import extract_js_functions


splitter = RecursiveCharacterTextSplitter(
    chunk_size=800,
    chunk_overlap=100
)


def fallback_chunking(doc, chunks):

    split_texts = splitter.split_text(
        doc["content"]
    )

    for chunk in split_texts:

        if chunk.strip():

            chunks.append({
                "type": "text",
                "content": chunk,
                "source": doc["path"]
            })


def smart_chunk_documents(documents):

    chunks = []

    for doc in documents:

        file_path = doc["path"]

        print(f"\nProcessing file: {file_path}")

        # ===== PYTHON AST CHUNKING =====
        if file_path.endswith(".py"):

            try:

                ast_chunks = extract_functions(file_path)

                print(f"Python AST chunks: {len(ast_chunks)}")

                if len(ast_chunks) > 0:

                    chunks.extend(ast_chunks)

                else:

                    print("No AST chunks found. Using fallback chunking.")

                    fallback_chunking(doc, chunks)

            except Exception as e:

                print(f"Python AST error: {e}")

                fallback_chunking(doc, chunks)

        # ===== JAVASCRIPT TREE-SITTER =====
        elif file_path.endswith(".js"):

            try:

                js_chunks = extract_js_functions(file_path)

                print(f"JS AST chunks: {len(js_chunks)}")

                if len(js_chunks) > 0:

                    chunks.extend(js_chunks)

                else:

                    print("No JS AST chunks found. Using fallback chunking.")

                    fallback_chunking(doc, chunks)

            except Exception as e:

                print(f"JS AST error: {e}")

                fallback_chunking(doc, chunks)

        # ===== FALLBACK FOR OTHER FILE TYPES =====
        else:

            fallback_chunking(doc, chunks)

    print(f"\nTotal chunks created: {len(chunks)}")

    return chunks