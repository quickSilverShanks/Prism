import requests
import streamlit as st

from utils.api import api
from utils.chat_utils import initialize_chat, get_chat_history, add_user_message, add_assistant_message


def render_llm_chat(settings: dict):

    initialize_chat()

    history = get_chat_history()

    # Display previous conversation
    # --------------------------------------------------
    for message in history:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    # User input
    # --------------------------------------------------
    if prompt := st.chat_input("Ask anything..."):

        add_user_message(prompt)

        with st.chat_message("user"):
            st.markdown(prompt)

        with st.chat_message("assistant"):

            with st.spinner("Thinking..."):

                try:
                    response = api.chat(
                        model=settings["model"],
                        system_prompt=settings["system_prompt"],
                        messages=get_chat_history(),
                        temperature=settings["temperature"],
                        top_p=settings["top_p"],
                        max_tokens=settings["max_tokens"],
                    )

                    answer = response["response"]

                except requests.exceptions.RequestException as ex:
                    answer = (
                        "❌ Unable to connect to the backend. "
                        f"Details: {str(ex)}"
                    )

                except Exception as ex:
                    st.exception(ex)      # Shows the full traceback in Streamlit
                    answer = (
                        "❌ An unexpected error occurred. "
                        "Please check the application logs."
                    )

            st.markdown(answer)

        add_assistant_message(answer)