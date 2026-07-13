import streamlit as st

from utils.file_utils import list_projects
from utils.project_utils import load_project


# Preview Configuration
# --------------------------------------------------------------

MARKDOWN_PREVIEW_LENGTH = 3000
CHUNK_PREVIEW_ROWS = 20
TABLE_PREVIEW_COUNT = 3
FIGURE_PREVIEW_COUNT = 3



@st.fragment
def render_explorer_tab():

    st.subheader("Document Explorer")
    projects = list_projects()

    if not projects:
        st.info("No processed projects available.")
        return

    selected_project = st.selectbox("Project", options=projects, format_func=lambda x: x.name, key="document_explorer_project")
    project = load_project(selected_project)


    # Markdown
    # --------------------------------------------------------------
    with st.expander("Markdown", expanded=False):
        if project.markdown:
            preview = project.markdown[:MARKDOWN_PREVIEW_LENGTH]
            st.caption(f"Showing first {MARKDOWN_PREVIEW_LENGTH:,} characters:\n")
            st.code(preview, language="markdown")
        else:
            st.info("Markdown not available.")

    # Chunks
    # --------------------------------------------------------------
    with st.expander("Chunks", expanded=False):
        if project.chunks.empty:
            st.info("Chunk data not available.")
        else:
            st.caption(f"Showing first {CHUNK_PREVIEW_ROWS} of {len(project.chunks)} chunks:\n")
            st.dataframe(project.chunks.head(CHUNK_PREVIEW_ROWS), use_container_width=True, hide_index=True)

    # Metadata
    # --------------------------------------------------------------
    with st.expander("Metadata", expanded=False):
        if project.metadata:
            st.json(project.metadata)
        else:
            st.info("Metadata not available.")

    # Tables
    # --------------------------------------------------------------
    with st.expander("Tables", expanded=False):
        if project.tables:
            table_items = list(project.tables.items())
            st.caption(f"Showing first {TABLE_PREVIEW_COUNT} of {len(table_items)} tables:\n")
            for title, table in table_items[:TABLE_PREVIEW_COUNT]:
                with st.expander(title):
                    st.code(table, language="markdown")
        else:
            st.info("No tables extracted.")

    # Figures
    # --------------------------------------------------------------
    with st.expander("Figures", expanded=False):
        if project.figures:
            figure_items = list(project.figures.items())
            st.caption(f"Showing first {FIGURE_PREVIEW_COUNT} of {len(figure_items)} figures:\n")
            for title, figure in figure_items[:FIGURE_PREVIEW_COUNT]:
                with st.expander(title):
                    st.write(figure)
            st.json(project.figures)
        else:
            st.info("No figures extracted.")