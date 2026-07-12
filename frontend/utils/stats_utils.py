from collections import Counter

import pandas as pd

from utils.models import FileInfo, ProjectData


def basic_statistics(chunks: pd.DataFrame) -> dict:
    """
    Compute basic statistics for a chunk dataframe.
    """

    if chunks.empty:
        return {}

    return {
        "num_chunks": len(chunks),
        "total_characters": int(chunks["text_length"].sum()),
        "average_chunk_length": float(chunks["text_length"].mean()),
        "median_chunk_length": float(chunks["text_length"].median()),
        "largest_chunk": int(chunks["text_length"].max()),
        "smallest_chunk": int(chunks["text_length"].min()),
    }



def chunk_length_distribution(chunks: pd.DataFrame) -> pd.Series:
    """
    Returns chunk lengths for plotting.
    """

    if chunks.empty:
        return pd.Series(dtype=int)

    return chunks["text_length"]



def heading_distribution(chunks: pd.DataFrame, level: int = 1) -> pd.Series:
    """
    Returns heading frequency.
    level=1 -> header_1
    level=2 -> header_2
    """

    if chunks.empty:
        return pd.Series(dtype=int)

    column = f"header_{level}"

    if column not in chunks.columns:
        return pd.Series(dtype=int)

    return chunks[column].replace("", "No Heading").fillna("No Heading").value_counts()



def word_frequency(chunks: pd.DataFrame, top_n: int = 20) -> pd.DataFrame:
    """
    Returns the most common words.
    """

    if chunks.empty:
        return pd.DataFrame(columns=["word", "count"])

    words = " ".join(chunks["content"]).lower().split()
    counts = Counter(words)

    return pd.DataFrame(
        counts.most_common(top_n),
        columns=["word", "count"],
    )



def metadata_summary(project: ProjectData) -> dict:
    """
    Nicely formats metadata for display.
    """

    metadata = project.metadata

    if not metadata:
        return {}

    return {
        "Project": metadata.get("project"),
        "Source": metadata.get("source"),
        "Paragraphs": metadata.get("paragraphs"),
        "File Size (bytes)": metadata.get("file_size_bytes"),
        "Parsed Timestamp": metadata.get("parsed_timestamp"),
    }



def artifact_statistics(project: ProjectData) -> dict:
    """
    Returns extracted artifact counts.
    """

    return {
        "num_tables": len(project.tables),
        "num_figures": len(project.figures),
    }