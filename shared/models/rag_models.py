from pydantic import BaseModel, Field
from shared.models.chat_models import ChatMessage
from backend.llm.prompts import RAG_SYSTEM_PROMPT, RAG_USER_PROMPT
from shared.config import Settings

settings = Settings()


class QueryPreprocessingSettings(BaseModel):
    multi_query: bool = False
    self_query: bool = False
    hyde: bool = False


class PostProcessingSettings(BaseModel):
    rerank: bool = False
    compression: bool = False


class RetrievalSettings(BaseModel):
    strategy: str = settings.RETRIEVAL_STRATEGY
    top_k: int = Field(default=settings.RETRIEVAL_TOP_K, ge=1)
    query_preprocessing: QueryPreprocessingSettings = Field(default_factory=QueryPreprocessingSettings)
    post_processing: PostProcessingSettings = Field(default_factory=PostProcessingSettings)


class GenerationSettings(BaseModel):
    model: str = settings.OLLAMA_CHAT_MODEL
    system_prompt: str = RAG_SYSTEM_PROMPT
    user_prompt: str = RAG_USER_PROMPT
    temperature: float = settings.RETRIEVAL_TEMPERATURE
    top_p: float = settings.RETRIEVAL_TOP_P
    max_tokens: int = settings.RETRIEVAL_MAX_TOKENS


class RAGChatRequest(BaseModel):
    project_name: str
    messages: list[ChatMessage]
    retrieval: RetrievalSettings
    generation: GenerationSettings


class SourceDocument(BaseModel):
    source: str
    chunk_id: int | None = None
    score: float | None = None
    content: str


class RAGChatResponse(BaseModel):
    response: str
    sources: list[SourceDocument] = Field(default_factory=list)