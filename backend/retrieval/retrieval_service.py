from shared.config import Settings
from backend.retrieval.semantic_retriever import semantic_search
from shared.models.rag_models import RAGChatRequest

settings= Settings()

STRATEGIES = {
    "semantic": semantic_search,   # dense vector similarity search using embeddings
    "hybrid": None,                # dense vector + BM25 search
    "bm25": None,                  # keyword-based lexical search
    "contextual": None,            # context-aware retrieval using enriched chunks
    "parent": None,                # parent-child document retrieval
    "graph": None,                 # knowledge graph retrieval
}


def retrieve(
    *,
    request: RAGChatRequest,
):
    retrieval_settings = request.retrieval
    handler = STRATEGIES.get(retrieval_settings.strategy)

    if handler is None:
        raise NotImplementedError(f"Retrieval strategy '{retrieval_settings.strategy}' is not implemented.")

    return handler(
        request=request,
        db_name=settings.MILVUS_DB,
        data_dir=settings.PROCESSED_PATH
    )