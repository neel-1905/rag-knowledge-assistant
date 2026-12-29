from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    FREELLM_API_KEY: str
    FREELLM_BASE_URL: str = "http://localhost:3001/v1"

    LLM_MODEL: str
    EMBEDDING_MODEL: str

    PINECONE_API_KEY: str = ""
    PINECONE_INDEX_NAME: str = "rag-knowledge-assistant"

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )


settings = Settings()  # type: ignore
