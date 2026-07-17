from dataclasses import dataclass, field
from pathlib import Path

import pandas as pd


@dataclass(frozen=True)
class FileInfo:
    """
    Generic representation of a project file.
    """
    name: str          # filename without extension
    filename: str      # filename with extension
    path: Path         # absolute/relative path
    extension: str     # .pdf, .md, .json, etc.


@dataclass
class ProjectData:
    """
    Holds all processed artifacts for a project.
    """
    source: FileInfo
    markdown: str = ""
    chunks: pd.DataFrame = field(default_factory=pd.DataFrame)
    metadata: dict = field(default_factory=dict)
    tables: dict = field(default_factory=dict)
    figures: dict = field(default_factory=dict)


@dataclass
class ChatSettings:
    model: str
    temperature: float
    top_p: float
    max_tokens: int
    system_prompt: str