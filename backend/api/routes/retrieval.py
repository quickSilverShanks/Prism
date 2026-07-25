from pathlib import Path
from fastapi import APIRouter

from backend.vectorstore.vectorize_milvusdb import Vectorizer
from shared.config import Settings

settings = Settings()


router = APIRouter(
    prefix="/retrieval",
    tags=["Retrieval"],
)


@router.get("/search")
def search(
    project_name:str,
    query: str,
    top_k: int = 5,
    data_dir:Path = settings.PROCESSED_PATH,
    db_name:str = settings.MILVUS_DB):

    vectorizer = Vectorizer(data_dir, project_name, db_name)
    results = vectorizer.search(query, top_k)

    return {
            "status": "success",
            "retrieved_docs": results
        }