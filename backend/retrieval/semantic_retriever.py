from pathlib import Path

from backend.vectorstore.vectorize_milvusdb import Vectorizer
from shared.models.rag_models import SourceDocument, RAGChatRequest


def semantic_search(
    *,
    request: RAGChatRequest,
    data_dir: Path,
    db_name: str,
) -> list[SourceDocument]:
    """
    Basic semantic vector search. Initially, leverages search method of Vectorizer class defined for data ingestion.
    Query preprocessing and post processing are intentionally ignored for now. They will be implemented in later phases.
    """

    query = request.messages[-1].content
    vectorizer = Vectorizer(data_dir=data_dir, project_name=request.project_name, db_name=db_name)
    results = vectorizer.search(query=query, top_k=request.retrieval.top_k)

    documents = []

    for hit in results[0]:
        entity = hit.entity

        documents.append(
            SourceDocument(
                source=entity.get("source"),
                chunk_id=entity.get("chunk_id"),
                score=hit.distance,
                content=entity.get("content"),
            )
        )

    return documents