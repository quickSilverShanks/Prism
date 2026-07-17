import streamlit as st

from components.llm_chat import render_llm_chat
from components.llm_settings import render_llm_settings


st.set_page_config(
    page_title="Prism | LLM Chat",
    page_icon="🔷",
    layout="wide",
)

st.title("💬 LLM Chat")
st.caption("Interact with your local Ollama-powered language model.")

settings = render_llm_settings()

render_llm_chat(settings)