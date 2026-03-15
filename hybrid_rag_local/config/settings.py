from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    DATA_DIR: str = "data"
    RAW_DIR: str = "data/raw"
    CHUNK_DIR: str = "data/chunks"
    EMBED_DIR: str = "data/embeddings"
    GRAPH_DIR: str = "data/graph"
    VECTOR_BACKEND: str = "faiss"
    GRAPH_BACKEND: str = "sqlite"

    class Config:
        env_file = ".env"

settings = Settings()
