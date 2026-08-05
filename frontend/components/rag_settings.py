import streamlit as st
from shared.config import Settings
settings = Settings()


def render_rag_settings() -> dict:
    with st.sidebar:

        st.header("RAG Settings")

        project_name = st.text_input("Project")     # later replace it with dropdown fetched from backend
        model = st.text_input("Model", value=settings.OLLAMA_CHAT_MODEL)
        retrieval_strategy = st.selectbox("Retrieval Strategy", ["semantic", "hybrid", "bm25", "contextual", "parent", "graph"], index=0)
        top_k = st.slider( "Top K", min_value=1, max_value=20, value=settings.RETRIEVAL_TOP_K)
        temperature = st.slider( "Temperature", 0.0, 2.0, settings.RETRIEVAL_TEMPERATURE)
        top_p = st.slider( "Top P", 0.0, 1.0, settings.RETRIEVAL_TOP_P)
        max_tokens = st.number_input( "Max Tokens", value=settings.RETRIEVAL_MAX_TOKENS)

    return {
        "project_name": project_name,

        "retrieval": {
            "strategy": retrieval_strategy,
            "top_k": top_k,
            "query_preprocessing": {
                "multi_query": False,
                "self_query": False,
                "hyde": False,
            },
            "post_processing": {
                "rerank": False,
                "compression": False,
            },
        },

        "generation": {
            "model": model,
            "temperature": temperature,
            "top_p": top_p,
            "max_tokens": max_tokens,
        },
    }