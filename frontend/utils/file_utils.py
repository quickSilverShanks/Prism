from pathlib import Path
from utils.models import FileInfo



# project directories
DATA_DIR = Path("data")
UPLOAD_DIR = DATA_DIR / "uploads"
PROCESSED_DIR = DATA_DIR / "processed"
MARKDOWN_DIR = PROCESSED_DIR / "markdown"
CHUNK_DIR = PROCESSED_DIR / "chunks"
TABLE_DIR = PROCESSED_DIR / "tables"
FIGURE_DIR = PROCESSED_DIR / "figures"
METADATA_DIR = PROCESSED_DIR / "metadata"


# create folders
for directory in [UPLOAD_DIR, MARKDOWN_DIR, CHUNK_DIR, TABLE_DIR, FIGURE_DIR, METADATA_DIR]:
    directory.mkdir(parents=True, exist_ok=True)



def save_uploaded_pdf(uploaded_file) -> Path:
    """
    Save uploaded Streamlit PDF into data/uploads.

    Returns
    -------
    Path: Saved PDF path.
    """

    save_path = UPLOAD_DIR / uploaded_file.name

    with open(save_path, "wb") as f:
        f.write(uploaded_file.getbuffer())

    return save_path



def _list_files(directory: Path, extension: str) -> list[FileInfo]:

    files = []

    for path in sorted(
        directory.glob(f"*{extension}"),
        key=lambda p: p.name.lower(),
    ):

        files.append(FileInfo(name=path.stem, filename=path.name, path=path, extension=path.suffix))

    return files


def list_uploaded_pdfs() -> list[FileInfo]:
    return _list_files(UPLOAD_DIR, ".pdf")

def list_markdown_files() -> list[FileInfo]:
    return _list_files(MARKDOWN_DIR, ".md")

def list_chunk_files() -> list[FileInfo]:
    return _list_files(CHUNK_DIR, ".json")

def list_projects() -> list[FileInfo]:
    return _list_files(METADATA_DIR, ".json")



# helper functions to check whether a file exists

def get_pdf_path(project: str) -> Path:
    return UPLOAD_DIR / f"{project}.pdf"

def get_markdown_path(project: str) -> Path:
    return MARKDOWN_DIR / f"{project}.md"

def get_chunk_path(project: str) -> Path:
    return CHUNK_DIR / f"{project}.json"

def get_metadata_path(project: str) -> Path:
    return METADATA_DIR / f"{project}.json"

def get_table_path(project: str) -> Path:
    return TABLE_DIR / f"{project}.json"

def get_figure_path(project: str) -> Path:
    return FIGURE_DIR / f"{project}.json"


def project_exists(project: str) -> bool:
    return get_metadata_path(project).exists()

def markdown_exists(project: str) -> bool:
    return get_markdown_path(project).exists()

def chunk_exists(project: str) -> bool:
    return get_chunk_path(project).exists()