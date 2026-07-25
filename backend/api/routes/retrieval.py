from pathlib import Path
from fastapi import APIRouter

from backend.vectorstore.vectorize_milvusdb import Vectorizer
from shared.models.rag_models import RAGChatRequest, RAGChatResponse

from backend.llm.rag_chain import invoke_rag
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

@router.post(
    "/rag/chat",
    response_model=RAGChatResponse,
    summary="RAG Chat: Retrieval and Generation",
)
def rag_chat(request: RAGChatRequest) -> RAGChatResponse:
    """
    Perform Retrieval-Augmented Generation (RAG) chat.
    """

    response = invoke_rag(request)

    return RAGChatResponse(
        response=response["response"],
        sources=response["sources"],
    )