from pathlib import Path
import requests

from utils.models import FileInfo
from utils.file_utils import PROCESSED_DIR
from shared.models.rag_models import ChatMessage, RetrievalSettings, GenerationSettings

BASE_URL = "http://backend:8000"


class PrismAPI:

    def __init__(self):
        self.base_url = BASE_URL.rstrip("/")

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

    # Chunking
    # --------------------------------------------------
    def chunk(self, markdown: FileInfo):
        return requests.post(
            f"{self.base_url}/chunking/document",
            params={
                "project_name": markdown.name,
                "data_dir": PROCESSED_DIR,
            },
        )
    
    # Vectorization
    # --------------------------------------------------
    def vectorize(
        self,
        chunks: FileInfo,
        db_name: str,
        replace_collection: bool = False,
        export: bool = False
    ):
        return requests.post(
            f"{self.base_url}/vectorstore/vectorize",
            params={
                "project_name": chunks.name,
                "data_dir": PROCESSED_DIR,
                "db_name": db_name,
                "export": export,
                "replace_collection": replace_collection,
            },
        )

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
    
    # Chat
    # --------------------------------------------------
    def chat(
        self,
        *,
        model: str,
        system_prompt: str,
        messages: list[dict],
        temperature: float,
        top_p: float,
        max_tokens: int,
    ):
        payload = {
            "model": model,
            "system_prompt": system_prompt,
            "messages": messages,
            "temperature": temperature,
            "top_p": top_p,
            "max_tokens": max_tokens,
        }

        response = requests.post(
            f"{self.base_url}/chat",
            json=payload,
        )

        response.raise_for_status()

        return response.json()

    # RAG Chat
    # --------------------------------------------------
    def rag_chat(
        self,
        project_name: str,
        messages: list[ChatMessage],
        retrieval: RetrievalSettings,
        generation: GenerationSettings,
    ):
        payload = {
            "project_name": project_name,
            "messages": messages,
            "retrieval": retrieval,
            "generation": generation,
        }

        response = requests.post(
            f"{self.base_url}/chat/rag",
            json=payload,
            timeout=120,
        )

        response.raise_for_status()

        return response.json()


api = PrismAPI()