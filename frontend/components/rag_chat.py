import requests
import streamlit as st

from utils.api import api
from utils.chat_utils import initialize_chat, get_chat_history, add_user_message, add_assistant_message


def render_rag_chat(settings: dict):

    initialize_chat()

    history = get_chat_history()

    for message in history:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    if prompt := st.chat_input("Ask about your project..."):

        add_user_message(prompt)

        with st.chat_message("user"):
            st.markdown(prompt)

        with st.chat_message("assistant"):

            with st.spinner("Searching..."):

                try:
                    response = api.rag_chat(
                        project_name=settings["project_name"],
                        messages=get_chat_history(),
                        retrieval=settings["retrieval"],
                        generation=settings["generation"],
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

        if response.get("sources"):
            with st.expander("Sources"):
                st.json(response["sources"])