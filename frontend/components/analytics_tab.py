import streamlit as st
import matplotlib.pyplot as plt
from wordcloud import WordCloud, STOPWORDS

from utils.file_utils import list_projects
from utils.project_utils import load_project
from utils.stats_utils import basic_statistics, chunk_length_distribution, heading_distribution, word_frequency, metadata_summary, artifact_statistics


# Configuration
# --------------------------------------------------------------

WORD_CLOUD_WIDTH = 1000
WORD_CLOUD_HEIGHT = 500
TOP_WORDS = 20

PRISM_STOPWORDS = STOPWORDS.union(
    {"figure", "table", "tables", "figures", "section", "sections", "page", "pages", "chapter", "chapters", "appendix", "document", "paper", "file", "files"}
)


@st.fragment
def render_document_analytics():

    st.subheader("Analytics")
    projects = list_projects()

    if not projects:
        st.info("No processed projects available.")
        return

    selected_project = st.selectbox("Project", options=projects, format_func=lambda x: x.name, key="analytics_project")
    project = load_project(selected_project, markdown=False, chunks=True, metadata=True, tables=True, figures=True)

    if project.chunks.empty:
        st.warning("No chunk information available.")
        return

    # Metrics
    # --------------------------------------------------------------

    stats = basic_statistics(project.chunks)
    artifacts = artifact_statistics(project)

    c1, c2, c3 = st.columns(3)
    c1.metric("Chunks", stats["num_chunks"])
    c2.metric("Characters", f"{stats['total_characters']:,}")
    c3.metric("Average Chunk", f"{stats['average_chunk_length']:.0f}")

    c1, c2, c3 = st.columns(3)
    c1.metric("Largest Chunk", stats["largest_chunk"])
    c2.metric("Tables", artifacts["num_tables"])
    c3.metric("Figures", artifacts["num_figures"])

    st.divider()

    # Metadata
    # --------------------------------------------------------------

    st.markdown("### Metadata")
    st.json(metadata_summary(project))
    st.divider()

    # Chunk Length Distribution
    # --------------------------------------------------------------

    st.markdown("### Chunk Length Distribution")
    st.bar_chart(chunk_length_distribution(project.chunks))
    st.divider()

    # Heading Distribution
    # --------------------------------------------------------------

    st.markdown("### Heading Distribution")
    level = st.selectbox("Heading Level", [1, 2, 3, 4, 5], index=0)
    st.bar_chart(heading_distribution(project.chunks, level=level))
    st.divider()

    # Word Frequency
    # --------------------------------------------------------------

    st.markdown("### Most Frequent Words")
    words = word_frequency(project.chunks, top_n=TOP_WORDS)
    st.dataframe(words, use_container_width=True, hide_index=True)
    st.bar_chart(words.set_index("word"))
    st.divider()

    # Word Cloud
    # --------------------------------------------------------------

    st.markdown("### Word Cloud")

    text = " ".join(project.chunks["content"].tolist())

    wordcloud = WordCloud(
        width=WORD_CLOUD_WIDTH,
        height=WORD_CLOUD_HEIGHT,
        background_color="white",
        stopwords=PRISM_STOPWORDS,
    ).generate(text)

    fig, ax = plt.subplots(figsize=(12, 6))
    ax.imshow(wordcloud, interpolation="bilinear")
    ax.axis("off")
    st.pyplot(fig)