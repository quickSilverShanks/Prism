import streamlit as st


CHAT_HISTORY_KEY = "chat_history"

ROLE_SYSTEM = "system"
ROLE_USER = "user"
ROLE_ASSISTANT = "assistant"


def initialize_chat():
    if CHAT_HISTORY_KEY not in st.session_state:
        st.session_state[CHAT_HISTORY_KEY] = []


def get_chat_history():
    return st.session_state[CHAT_HISTORY_KEY]


def create_message(role: str, content: str) -> dict:
    return {
        "role": role,
        "content": content,
    }


def add_user_message(content: str):
    st.session_state[CHAT_HISTORY_KEY].append(create_message(ROLE_USER, content))


def add_assistant_message(content: str):
    st.session_state[CHAT_HISTORY_KEY].append(create_message(ROLE_ASSISTANT, content))


def clear_chat():
    """Clear the current chat history."""
    st.session_state[CHAT_HISTORY_KEY] = []


def reset_chat():
    """Reset all chat-related session state."""
    clear_chat()