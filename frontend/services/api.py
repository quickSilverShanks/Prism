from pathlib import Path

import requests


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

    def ingest(
        self,
        filename: str,
        input_path: Path,
        output_root: Path,
    ):

        return requests.post(
            f"{self.base_url}/ingestion/pdf2md",
            params={
                "filename": filename,
                "input_path": str(input_path),
                "output_root": str(output_root),
            },
        )


    # --------------------------------------------------
    # Chunking
    # --------------------------------------------------

    def chunk(
        self,
        project_name: str,
        data_dir: Path,
    ):

        return requests.post(
            f"{self.base_url}/chunking/chunk",
            params={
                "project_name": project_name,
                "data_dir": str(data_dir),
            },
        )


    # --------------------------------------------------
    # Vectorization
    # --------------------------------------------------

    def vectorize(
        self,
        project_name: str,
        data_dir: Path,
        db_name: str,
        collection_name: str,
        replace_collection: bool = False,
    ):

        return requests.post(
            f"{self.base_url}/vectorize/vectorize",
            params={
                "project_name": project_name,
                "data_dir": str(data_dir),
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