from pathlib import Path
import requests

from utils.models import FileInfo
from utils.file_utils import PROCESSED_DIR

BASE_URL = "http://backend:8000"


class PrismAPI:

    def __init__(self):

        self.base_url = BASE_URL.rstrip("/")


    # --------------------------------------------------
    # Health
    # --------------------------------------------------

    def health(self):

        return requests.get(
            f"{self.base_url}/health/status"
        )


    def services(self):

        return requests.get(
            f"{self.base_url}/health/services"
        )


    # --------------------------------------------------
    # Ingestion
    # --------------------------------------------------

    def ingest(self, pdf: FileInfo):

        return requests.post(
            f"{self.base_url}/ingestion/pdf2md",
            params={
                "filename": pdf.name,
                "input_path": pdf.path.parent,
                "output_root": PROCESSED_DIR,
            },
        )


    # --------------------------------------------------
    # Chunking
    # --------------------------------------------------

    def chunk(self, markdown: FileInfo):

        return requests.post(
            f"{self.base_url}/chunking/chunk",
            params={
                "project_name": markdown.name,
                "data_dir": PROCESSED_DIR,
            },
        )


    # --------------------------------------------------
    # Vectorization
    # --------------------------------------------------

    def vectorize(
        self,
        chunks: FileInfo,
        db_name: str,
        collection_name: str,
        replace_collection: bool = False,
    ):

        return requests.post(
            f"{self.base_url}/vectorize/vectorize",
            params={
                "project_name": chunks.name,
                "data_dir": PROCESSED_DIR,
                "db_name": db_name,
                "collection_name": collection_name,
                "replace_collection": replace_collection,
            },
        )


    # --------------------------------------------------
    # Search
    # --------------------------------------------------

    def search(
        self,
        query: str,
        db_name: str,
        collection_name: str,
        top_k: int = 5,
    ):

        return requests.post(
            f"{self.base_url}/search",
            params={
                "query": query,
                "db_name": db_name,
                "collection_name": collection_name,
                "top_k": top_k,
            },
        )


api = PrismAPI()