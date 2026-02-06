import json
import logging
from pathlib import Path
import faiss

logger = logging.getLogger("rag.store")

STORAGE_DIR = Path(__file__).resolve().parents[3] / "storage"
FAISS_INDEX_PATH = STORAGE_DIR / "faiss.index"
METADATA_PATH = STORAGE_DIR / "metadata.json"


def load_index_and_metadata():
    if not FAISS_INDEX_PATH.exists():
        raise RuntimeError(f"FAISS index not found at {FAISS_INDEX_PATH}")

    if not METADATA_PATH.exists():
        raise RuntimeError(f"Metadata not found at {METADATA_PATH}")

    index = faiss.read_index(str(FAISS_INDEX_PATH))

    with open(METADATA_PATH, "r", encoding="utf-8") as f:
        metadata = json.load(f)

    if index.ntotal != len(metadata):
        raise RuntimeError(
            f"Mismatch: FAISS has {index.ntotal} vectors but metadata has {len(metadata)} entries"
        )

    logger.info(f"Loaded FAISS index with {index.ntotal} vectors")
    logger.info(f"Loaded metadata entries: {len(metadata)}")

    return index, metadata
