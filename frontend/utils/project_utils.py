import json

import pandas as pd

from utils.models import FileInfo, ProjectData
from utils.file_utils import (
    get_chunk_path,
    get_figure_path,
    get_markdown_path,
    get_metadata_path,
    get_table_path,
)



def load_markdown(project: FileInfo) -> str:
    """
    Load markdown content for a project.
    """

    markdown_file = get_markdown_path(project.name)

    if not markdown_file.exists():
        return ""

    return markdown_file.read_text(
        encoding="utf-8",
    )



def load_chunks(project: FileInfo) -> pd.DataFrame:
    """
    Load chunk JSON as a DataFrame.
    """

    chunk_file = get_chunk_path(project.name)

    if not chunk_file.exists():
        return pd.DataFrame()

    return pd.read_json(chunk_file)



def load_metadata(project: FileInfo) -> dict:
    """
    Load project metadata.
    """

    metadata_file = get_metadata_path(project.name)

    if not metadata_file.exists():
        return {}

    with open(metadata_file, encoding="utf-8") as f:
        return json.load(f)



def load_tables(project: FileInfo) -> dict:
    """
    Load extracted tables.
    """

    table_file = get_table_path(project.name)

    if not table_file.exists():
        return {}

    with open(table_file, encoding="utf-8") as f:
        return json.load(f)



def load_figures(project: FileInfo) -> dict:
    """
    Load extracted figures.
    """

    figure_file = get_figure_path(project.name)

    if not figure_file.exists():
        return {}

    with open(figure_file, encoding="utf-8") as f:
        return json.load(f)



def load_project(
    project: FileInfo,
    markdown: bool = True,
    chunks: bool = True,
    metadata: bool = True,
    tables: bool = True,
    figures: bool = True
) -> ProjectData:
    """
    Load selected artifacts for a project.
    """

    data = ProjectData(source=project)

    if markdown:
        data.markdown = load_markdown(project)
    if chunks:
        data.chunks = load_chunks(project)
    if metadata:
        data.metadata = load_metadata(project)
    if tables:
        data.tables = load_tables(project)
    if figures:
        data.figures = load_figures(project)

    return data