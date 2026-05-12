import streamlit as st
from repo_analyzer import analyze_repository

from github_loader import clone_repo
from ingest import load_code_files
from smart_chunking import smart_chunk_documents
from embed import create_embeddings

from hybrid import hybrid_search
from rerank import rerank
from llm import generate_answer


st.title("Codebase RAG Assistant")


# ===== SESSION STATE =====
if "indexed" not in st.session_state:
    st.session_state.indexed = False

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []


# ===== REPO INPUT =====
repo_url = st.text_input(
    "Enter GitHub Repository URL"
)


# ===== INDEX BUTTON =====
if st.button("Clone & Index Repository"):

    try:

        # ===== RESET CHAT HISTORY =====
        st.session_state.chat_history = []

        # ===== CLONE =====
        with st.spinner("Cloning repository..."):

            repo_path = clone_repo(repo_url)

        # ===== LOAD FILES =====
        with st.spinner("Loading files..."):

            docs = load_code_files(repo_path)

            st.write(f"Documents loaded: {len(docs)}")

        # ===== REPOSITORY ANALYSIS =====
        repo_summary = analyze_repository(docs)

        # ===== SMART CHUNKING =====
        with st.spinner("Chunking code..."):

            chunks = smart_chunk_documents(docs)

            # Insert repository summary at top priority
            chunks.insert(0, repo_summary)

            st.write(f"Chunks created: {len(chunks)}")

        if len(chunks) == 0:

            st.error("No chunks created.")

        else:

            # ===== CREATE EMBEDDINGS =====
            with st.spinner("Creating embeddings..."):

                create_embeddings(chunks)

            st.session_state.indexed = True

            st.success(
                "Repository indexed successfully!"
            )

    except Exception as e:

        st.error(f"Indexing Error: {e}")


# ===== QUESTION INPUT =====
if st.session_state.indexed:

    query = st.text_input(
        "Ask a question about the repository"
    )

else:

    st.info(
        "Please clone & index a repository first."
    )

    query = None


# ===== QA =====
if st.button("Ask Question"):

    if not st.session_state.indexed:

        st.warning(
            "Please index a repository first."
        )

    elif not query:

        st.warning(
            "Please enter a question."
        )

    else:

        try:

            # ===== BUILD CONVERSATION CONTEXT =====
            conversation_context = ""

            for chat in st.session_state.chat_history[-3:]:

                conversation_context += (
                    f"User: {chat['question']}\n"
                    f"Assistant: {chat['answer']}\n\n"
                )

            enhanced_query = f"""
Conversation History:
{conversation_context}

Current Question:
{query}
"""

            # ===== RETRIEVAL =====
            with st.spinner(
                "Retrieving relevant code..."
            ):

                results = hybrid_search(
                    enhanced_query,
                    top_k=10
                )

                reranked_results = rerank(
                    enhanced_query,
                    results
                )

                context = "\n\n".join(
                    [
                        r["content"]
                        for r in reranked_results
                    ]
                )

            # ===== GENERATION =====
            with st.spinner(
                "Generating answer..."
            ):

                answer = generate_answer(
                    enhanced_query,
                    context
                )

            # ===== SAVE CHAT HISTORY =====
            st.session_state.chat_history.append({
                "question": query,
                "answer": answer
            })

            # ===== DISPLAY ANSWER =====
            st.subheader("Answer")

            st.write(answer)

        except Exception as e:

            st.error(f"QA Error: {e}")


# ===== CONVERSATION HISTORY =====
if len(st.session_state.chat_history) > 0:

    st.subheader("Conversation History")

    for chat in reversed(
        st.session_state.chat_history
    ):

        st.markdown(
            f"**You:** {chat['question']}"
        )

        st.markdown(
            f"**Assistant:** {chat['answer']}"
        )

        st.markdown("---")