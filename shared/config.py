from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):

    # Application
    # ----------------------------------------------------------
    APP_NAME: str = "Prism"
    APP_ENV: str = "development"
    LOG_LEVEL: str = "INFO"

    UPLOAD_PATH: str
    PROCESSED_PATH: str

    # PostgreSQL
    # ----------------------------------------------------------
    POSTGRES_DB: str
    POSTGRES_USER: str
    POSTGRES_PASSWORD: str

    POSTGRES_HOST: str
    POSTGRES_PORT: int

    # Milvus
    # ----------------------------------------------------------
    MILVUS_HOST: str
    MILVUS_PORT: int
    MILVUS_DB: str

    # Ollama
    # ----------------------------------------------------------
    OLLAMA_BASE_URL: str
    OLLAMA_CHAT_MODEL: str
    OLLAMA_EMBEDDING_MODEL: str
    OLLAMA_RERANKER_MODEL: str

    OLLAMA_MAX_TOKENS: int
    OLLAMA_TEMPERATURE: float
    OLLAMA_TOP_P: float

    # HuggingFace (future plans)
    # ----------------------------------------------------------
    MODEL_CHAT: str
    MODEL_EMBEDDING: str
    MODEL_RERANKER: str

    # Chunking
    # ----------------------------------------------------------
    CHUNK_SIZE: int
    CHUNK_OVERLAP: int

    # RAG
    # ----------------------------------------------------------
    RETRIEVAL_STRATEGY: str
    RETRIEVAL_TOP_K: int = 5
    RETRIEVAL_TEMPERATURE: float = 0.2
    RETRIEVAL_TOP_P: float = 0.95
    RETRIEVAL_MAX_TOKENS: int = 2048

    # Pydantic Settings
    # ----------------------------------------------------------
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )