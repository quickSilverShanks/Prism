from typing import Literal
from pydantic import BaseModel

from shared.config import Settings
settings = Settings()

class ChatMessage(BaseModel):
    role: Literal["system", "user", "assistant"]
    content: str


class ChatRequest(BaseModel):
    model: str = settings.OLLAMA_CHAT_MODEL
    system_prompt: str = ""
    messages: list[ChatMessage]
    temperature: float = settings.OLLAMA_TEMPERATURE
    top_p: float = settings.OLLAMA_TOP_P
    max_tokens: int = settings.OLLAMA_MAX_TOKENS


class ChatResponse(BaseModel):
    response: str