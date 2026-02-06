from pathlib import Path
import logging

logger = logging.getLogger("rag.kb")

KB_DIR = Path(__file__).resolve().parents[3] / "kb"


def load_pdf_files():
    if not KB_DIR.exists():
        raise RuntimeError(f"KB directory not found at {KB_DIR}")

    pdf_files = list(KB_DIR.glob("*.pdf"))

    if not pdf_files:
        raise RuntimeError("No PDF files found in kb/ directory")

    logger.info(f"Found {len(pdf_files)} PDF files")
    for pdf in pdf_files:
        logger.info(f"KB file detected: {pdf.name}")

    return pdf_files
