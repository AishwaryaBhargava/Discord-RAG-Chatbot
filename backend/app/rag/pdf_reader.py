from pypdf import PdfReader
import logging

logger = logging.getLogger("rag.pdf")


def extract_text_by_page(pdf_path):
    reader = PdfReader(str(pdf_path))
    pages = []

    for page_number, page in enumerate(reader.pages, start=1):
        text = page.extract_text()
        if text:
            pages.append(
                {
                    "page_number": page_number,
                    "text": text.strip(),
                }
            )
        else:
            logger.warning(
                f"No text extracted from {pdf_path.name}, page {page_number}"
            )

    logger.info(
        f"Extracted {len(pages)} text pages from {pdf_path.name}"
    )

    return pages
