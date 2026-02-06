import os
from dotenv import load_dotenv

# Load .env once, early
load_dotenv()

class Settings:
    # App
    APP_NAME: str = os.getenv("APP_NAME", "Discord RAG Backend")
    ENV: str = os.getenv("ENV", "local")

    # Azure DeepSeek
    AZURE_DEEPSEEK_ENDPOINT: str | None = os.getenv("AZURE_DEEPSEEK_ENDPOINT")
    AZURE_DEEPSEEK_API_KEY: str | None = os.getenv("AZURE_DEEPSEEK_API_KEY")
    AZURE_DEEPSEEK_DEPLOYMENT: str | None = os.getenv("AZURE_DEEPSEEK_DEPLOYMENT")

    # RAG
    CHUNK_SIZE: int = int(os.getenv("CHUNK_SIZE", 500))
    CHUNK_OVERLAP: int = int(os.getenv("CHUNK_OVERLAP", 100))
    TOP_K: int = int(os.getenv("TOP_K", 5))
    MAX_DISTANCE: float = float(os.getenv("MAX_DISTANCE", 1.2))

    # Storage paths
    BASE_DIR = os.path.abspath(
        os.path.join(os.path.dirname(__file__), "../../../")
    )

    STORAGE_DIR = os.getenv(
        "STORAGE_DIR",
        os.path.join(BASE_DIR, "storage")
    )

    FAISS_INDEX_PATH = os.path.join(STORAGE_DIR, "faiss.index")
    METADATA_PATH = os.path.join(STORAGE_DIR, "metadata.json")

    # Timeouts
    LLM_TIMEOUT: int = int(os.getenv("LLM_TIMEOUT", 30))

    # Retry policy
    LLM_MAX_RETRIES: int = int(os.getenv("LLM_MAX_RETRIES", 3))
    LLM_RETRY_BACKOFF: float = float(os.getenv("LLM_RETRY_BACKOFF", 1.5))


settings = Settings()
