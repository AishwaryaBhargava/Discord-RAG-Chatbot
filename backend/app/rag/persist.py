import json
import logging
from pathlib import Path
import faiss

logger = logging.getLogger("rag.persist")

STORAGE_DIR = Path(__file__).resolve().parents[3] / "storage"
FAISS_INDEX_PATH = STORAGE_DIR / "faiss.index"
METADATA_PATH = STORAGE_DIR / "metadata.json"


def save_faiss_index(index):
    STORAGE_DIR.mkdir(parents=True, exist_ok=True)
    faiss.write_index(index, str(FAISS_INDEX_PATH))
    logger.info(f"FAISS index saved to {FAISS_INDEX_PATH}")


def save_metadata(metadata: list[dict]):
    STORAGE_DIR.mkdir(parents=True, exist_ok=True)
    with open(METADATA_PATH, "w", encoding="utf-8") as f:
        json.dump(metadata, f, indent=2)
    logger.info(f"Metadata saved to {METADATA_PATH}")
