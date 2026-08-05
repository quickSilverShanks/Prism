import streamlit as st

from components.rag_chat import render_rag_chat
from components.rag_settings import render_rag_settings


st.set_page_config(
    page_title="Prism | RAG Chat",
    page_icon="🔷",
    layout="wide",
)

st.title("📚 RAG Chat")

settings = render_rag_settings()

render_rag_chat(settings)