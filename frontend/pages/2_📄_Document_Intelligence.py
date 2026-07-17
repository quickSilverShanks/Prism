import streamlit as st

from components.upload_tab import render_upload_tab
from components.explorer_tab import render_explorer_tab
from components.analytics_tab import render_analytics_tab


st.set_page_config(
    page_title="Prism | Doc.Intel",
    page_icon="🔷",
    layout="wide",
)

st.title("📄 Document Intelligence")

tab1, tab2, tab3 = st.tabs(["Upload & Process", "Document Explorer", "Analytics"])



with tab1:
    render_upload_tab()

with tab2:
    render_explorer_tab()

with tab3:
    render_analytics_tab()