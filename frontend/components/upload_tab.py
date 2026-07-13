import streamlit as st

from utils.api import api

from utils.file_utils import save_uploaded_pdf, list_uploaded_pdfs, list_markdown_files, list_chunk_files


@st.fragment
def render_upload_tab():

    st.subheader("Upload & Process")

    # Upload New PDF
    # --------------------------------------------------------------
    st.markdown("### Upload PDF")
    uploaded_file = st.file_uploader("Select a PDF", type=["pdf"], key="pdf_upload")

    if st.button("Upload", use_container_width=True):
        if uploaded_file is None:
            st.warning("Please select a PDF.")
        else:
            save_uploaded_pdf(uploaded_file)
            st.success(f"{uploaded_file.name} uploaded successfully.")
            st.rerun()      # refresh page so dropdowns immediately show new file

    st.divider()

    # Parse PDF
    # --------------------------------------------------------------
    st.markdown("### Parse PDF")
    pdf_files = list_uploaded_pdfs()

    if not pdf_files:
        st.info("No uploaded PDFs found.")
    else:
        selected_pdf = st.selectbox("Source PDF", options=pdf_files, format_func=lambda x: x.filename, key="parse_pdf")
        if st.button("Parse", use_container_width=True):
            with st.spinner("Parsing PDF..."):
                response = api.ingest(selected_pdf)
            if response.ok:
                st.success("Markdown created successfully.")
                st.rerun()
            else:
                st.error(response.text)

    st.divider()

    # Chunk Markdown
    # --------------------------------------------------------------
    st.markdown("### Chunk Markdown")
    markdown_files = list_markdown_files()

    if not markdown_files:
        st.info("No markdown files available.")
    else:
        selected_markdown = st.selectbox("Markdown File", options=markdown_files, format_func=lambda x: x.filename, key="chunk_markdown")
        if st.button("Chunk", use_container_width=True):
            with st.spinner("Creating chunks..."):
                response = api.chunk(selected_markdown)
            if response.ok:
                st.success("Chunking completed.")
                st.rerun()
            else:
                st.error(response.text)

    st.divider()

    # Vectorize
    # --------------------------------------------------------------
    st.markdown("### Vectorize Chunks")
    chunk_files = list_chunk_files()

    if not chunk_files:
        st.info("No chunk files available.")
    else:
        selected_chunks = st.selectbox("Chunk File", options=chunk_files, format_func=lambda x: x.filename, key="vectorize_chunks")
        col1, col2 = st.columns(2)
        with col1:
            db_name = st.text_input("Database", value="prism")
        with col2:
            collection_name = st.text_input("Collection", value="document_chunks")
        replace_collection = st.checkbox("Replace Existing Collection", value=False)
        if st.button("Vectorize", use_container_width=True):
            with st.spinner("Generating embeddings..."):
                response = api.vectorize(
                    selected_chunks,
                    db_name=db_name,
                    collection_name=collection_name,
                    replace_collection=replace_collection,
                )
            if response.ok:
                st.success("Vectorization completed.")
            else:
                st.error(response.text)