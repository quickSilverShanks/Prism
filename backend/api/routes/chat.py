from fastapi import APIRouter

from backend.llm.chat_service import ChatService
from shared.models.chat_models import ChatRequest, ChatResponse
from shared.models.rag_models import RAGChatRequest, RAGChatResponse
from backend.llm.rag_chain import invoke_rag


router = APIRouter(
    prefix="/chat",
    tags=["Chat"],
)


@router.post("", response_model=ChatResponse)
def chat(request: ChatRequest):

    service = ChatService(model=request.model, temperature=request.temperature, top_p=request.top_p, max_tokens=request.max_tokens)

    response = service.generate(
        system_prompt=request.system_prompt,
        messages=[ message.model_dump() for message in request.messages]
        )

    return ChatResponse(response=response)

@router.post(
    "/rag",
    response_model=RAGChatResponse,
    summary="RAG Chat: Retrieval and Generation",
)
def rag_chat(request: RAGChatRequest) -> RAGChatResponse:
    """
    Perform Retrieval-Augmented Generation (RAG) chat.
    """

    response = invoke_rag(request)
    
    return response