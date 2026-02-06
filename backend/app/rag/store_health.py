import os
from app.core.config import settings

def is_store_ready() -> dict:
    index_path = settings.FAISS_INDEX_PATH
    metadata_path = settings.METADATA_PATH

    status = {
        "faiss_index_exists": os.path.exists(index_path),
        "metadata_exists": os.path.exists(metadata_path),
    }

    status["ready"] = all(status.values())
    return status
