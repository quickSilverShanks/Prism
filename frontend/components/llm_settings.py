import streamlit as st

from shared.config import Settings
from utils.chat_utils import clear_chat

settings = Settings()


def render_llm_settings():

    with st.sidebar:

        st.header("LLM Settings")

        model = st.text_input("Model", value=settings.OLLAMA_CHAT_MODEL)
        temperature = st.slider("Temperature", min_value=0.0, max_value=2.0, value=settings.OLLAMA_TEMPERATURE, step=0.1)
        top_p = st.slider("Top P", min_value=0.0, max_value=1.0, value=settings.OLLAMA_TOP_P, step=0.05)
        max_tokens = st.number_input("Max Tokens", min_value=128, max_value=8192, value=settings.OLLAMA_MAX_TOKENS, step=128)
        system_prompt = st.text_area("System Prompt", value="You are a helpful AI assistant.", height=120)

        st.divider()

        if st.button("🗑️ Clear Chat", use_container_width=True):
            clear_chat()
            # st.rerun()

    return {
        "model": model,
        "temperature": temperature,
        "top_p": top_p,
        "max_tokens": max_tokens,
        "system_prompt": system_prompt,
    }