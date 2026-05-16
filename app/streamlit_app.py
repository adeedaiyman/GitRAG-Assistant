import streamlit as st

from repo_analyzer import analyze_repository

from github_loader import clone_repo

from ingest import (
    load_code_files,
    load_knowledge_base
)

from smart_chunking import smart_chunk_documents

from embed import create_embeddings

from hybrid import hybrid_search

from llm import generate_answer


# =========================================================
# PAGE CONFIG
# =========================================================
st.set_page_config(
    page_title="GitRAG Assistant",
    page_icon="🤖",
    layout="wide"
)


# =========================================================
# SESSION STATE
# =========================================================
if "indexed" not in st.session_state:
    st.session_state.indexed = False

if "docs_count" not in st.session_state:
    st.session_state.docs_count = 0

if "chunks_count" not in st.session_state:
    st.session_state.chunks_count = 0


# =========================================================
# CUSTOM CSS
# =========================================================
st.markdown(
    """
    <style>

    .stApp {
        background-color: #f5f7fb;
    }

    .block-container {
        padding-top: 2rem;
        padding-bottom: 2rem;
        max-width: 1200px;
    }

    .title {
        font-size: 64px;
        font-weight: 800;
        color: #0f172a;
        margin-bottom: 8px;
    }

    .subtitle {
        font-size: 20px;
        color: #64748b;
        margin-bottom: 35px;
    }

    .custom-card {

        background: rgba(255,255,255,0.8);

        backdrop-filter: blur(10px);

        border: 1px solid rgba(255,255,255,0.2);

        padding: 28px;

        border-radius: 22px;

        box-shadow:
            0 8px 32px rgba(15,23,42,0.08);

        margin-bottom: 24px;
    }

    .answer-box {

        background: white;

        padding: 20px;

        border-radius: 22px;

        border-left: 6px solid #2563eb;

        box-shadow:
            0 8px 32px rgba(15,23,42,0.08);

        margin-top: 25px;
    }

    .stButton > button {

        width: 100%;

        background: linear-gradient(
            135deg,
            #2563eb,
            #7c3aed
        );

        color: white;

        border: none;

        border-radius: 14px;

        padding: 14px 24px;

        font-size: 17px;

        font-weight: 600;

        transition: 0.3s ease;
    }

    .stButton > button:hover {

        transform: translateY(-2px);

        box-shadow:
            0 8px 20px rgba(37,99,235,0.25);
    }

    .stTextInput input {

        background: white;

        border-radius: 14px;

        border: 1px solid #dbe4f0;

        padding: 14px;

        font-size: 16px;
    }

    h1, h2, h3 {
        color: #0f172a;
    }

    </style>
    """,
    unsafe_allow_html=True
)


# =========================================================
# HEADER
# =========================================================
st.markdown(
    """
    <div class='title'>
        🤖 GitRAG Assistant
    </div>

    <div class='subtitle'>
        AI-powered GitHub Repository Understanding & Troubleshooting Assistant
    </div>
    """,
    unsafe_allow_html=True
)


# =========================================================
# LAYOUT
# =========================================================
left_col, right_col = st.columns([3, 1])


# =========================================================
# LEFT SECTION
# =========================================================
with left_col:

    # =====================================================
    # REPOSITORY SECTION
    # =====================================================
    st.markdown(
        "<div class='custom-card'>",
        unsafe_allow_html=True
    )

    st.subheader("🔗 Step 1: Add Repository")

    repo_url = st.text_input(
        "Paste GitHub Repository URL"
    )

    index_button = st.button(
        "🚀 Clone & Index Repository"
    )

    if index_button:

        try:

            # ===== CLONE =====
            with st.spinner(
                "Cloning repository..."
            ):

                repo_path = clone_repo(
                    repo_url
                )

            # ===== LOAD FILES =====
            with st.spinner(
                "Loading repository files..."
            ):

                repo_docs = load_code_files(
                    repo_path
                )

                kb_docs = load_knowledge_base()

                docs = repo_docs + kb_docs

            # ===== ANALYZE =====
            with st.spinner(
                "Analyzing repository..."
            ):

                repo_summary = analyze_repository(
                    docs
                )

                chunks = smart_chunk_documents(
                    docs
                )

                chunks.insert(
                    0,
                    repo_summary
                )

            # ===== EMBEDDINGS =====
            with st.spinner(
                "Creating embeddings..."
            ):

                create_embeddings(chunks)

            # ===== SESSION STATE =====
            st.session_state.indexed = True

            st.session_state.docs_count = len(
                docs
            )

            st.session_state.chunks_count = len(
                chunks
            )

            st.success(
                "✅ Repository indexed successfully!"
            )

        except Exception as e:

            st.error(
                f"❌ Indexing Error: {e}"
            )

    st.markdown(
        "</div>",
        unsafe_allow_html=True
    )

    # =====================================================
    # QUESTION ANSWERING
    # =====================================================
    if st.session_state.indexed:

        st.markdown(
            "<div class='custom-card'>",
            unsafe_allow_html=True
        )

        st.subheader("💬 Step 2: Ask Questions")

        query = st.text_input(
            "Ask anything about the repository"
        )

        ask_button = st.button(
            "🧠 Ask Question"
        )

        if ask_button and query:

            try:

                # ===== RETRIEVAL =====
                with st.spinner(
                    "Retrieving repository context..."
                ):

                    results = hybrid_search(
                        query,
                        top_k=3
                    )

                    context = "\n\n".join(
                        [
                            r["content"][:1200]
                            for r in results[:3]
                        ]
                    )

                # ===== GENERATION =====
                with st.spinner(
                    "Generating answer..."
                ):

                    answer = generate_answer(
                        query,
                        context
                    )

                # ===== ANSWER CARD =====
                st.markdown(
                    """
                    <div class='answer-box'>
                    <h2>📌 Answer</h2>
                    </div>
                    """,
                    unsafe_allow_html=True
                )

                # ===== CLEAN MARKDOWN RENDER =====
                st.markdown(answer)

            except Exception as e:

                st.error(
                    f"❌ QA Error: {e}"
                )

        st.markdown(
            "</div>",
            unsafe_allow_html=True
        )

    else:

        st.info(
            "Please index a repository first."
        )


# =========================================================
# RIGHT SECTION
# =========================================================
with right_col:

    # =====================================================
    # FEATURES
    # =====================================================
    st.markdown(
        "<div class='custom-card'>",
        unsafe_allow_html=True
    )

    st.subheader("⚡ Core Features")

    st.markdown(
        """
        ✅ AST-aware chunking  
        ✅ Hybrid retrieval (FAISS + BM25)  
        ✅ Repository metadata analysis  
        ✅ Knowledge-base troubleshooting  
        ✅ GitHub repository ingestion  
        ✅ LLM-powered repository Q&A  
        """
    )

    st.markdown(
        "</div>",
        unsafe_allow_html=True
    )

    # =====================================================
    # STATS
    # =====================================================
    st.markdown(
        "<div class='custom-card'>",
        unsafe_allow_html=True
    )

    st.subheader("📊 Repository Stats")

    if st.session_state.indexed:

        st.metric(
            "Documents",
            st.session_state.docs_count
        )

        st.metric(
            "Chunks",
            st.session_state.chunks_count
        )

    else:

        st.write(
            "No repository indexed yet."
        )

    st.markdown(
        "</div>",
        unsafe_allow_html=True
    )