import streamlit as st

st.set_page_config(
    page_title="Prism | Home",
    page_icon="🔷",
    layout="wide",
)

st.title("🔷 Prism")
# st.image("../static/prism_header.png")
st.subheader("Agentic RAG for Project Intelligence")


st.markdown(
    """
Prism is a local-first AI platform for intelligent interaction with documents,
source code and enterprise knowledge.

It combines modern Retrieval-Augmented Generation (RAG), local Large Language
Models, vector search and agentic workflows to provide explainable,
context-aware responses while keeping your data entirely under your control.
"""
)

st.divider()


st.header("Features")

c1, c2 = st.columns(2)

with c1:

    st.markdown(
        """
- 📄 Document Intelligence
- 💻 Code Intelligence
- 🧠 Agentic RAG
- 🔍 Hybrid Retrieval
- 🗂 Metadata-aware Search
- 📚 Local Knowledge Bases
"""
    )

with c2:

    st.markdown(
        """
- 🤖 Ollama-powered LLMs
- 🧩 Milvus Vector Store
- 🐘 PostgreSQL Metadata
- ⚡ FastAPI Backend
- 🎨 Streamlit Interface
- 🔒 Local-first Architecture
"""
    )


st.divider()


st.header("Getting Started")


st.markdown(
    """
1. Open **Document Intelligence**.
2. Upload a PDF document.
3. Parse, chunk and vectorize it.
4. Open **RAG Chat**.
5. Select the processed project.
6. Start asking questions.
"""
)


st.divider()


st.header("Architecture")

st.info(
    """
Prism follows a modular architecture:

Streamlit → FastAPI → Ingestion → Chunking → Vectorization →
Milvus / PostgreSQL → LangGraph → Ollama
"""
)


st.divider()


st.caption("Built with ❤️ using FastAPI, Streamlit, LangGraph, Milvus and Ollama.")