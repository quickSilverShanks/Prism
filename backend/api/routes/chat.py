from fastapi import APIRouter

from backend.llm.chat_service import ChatService
from backend.models.chat_models import ChatRequest, ChatResponse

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