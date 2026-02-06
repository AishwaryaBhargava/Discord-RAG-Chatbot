import logging
from collections import OrderedDict

from app.services.retrieval_service import retrieve_context
from app.rag.prompt_builder import SYSTEM_PROMPT, build_user_prompt
from app.rag.llm_client import AzureDeepSeekClient
from app.schemas.citations import Citation

logger = logging.getLogger("services.rag")


def _unique_citations(chunks: list[dict]) -> list[Citation]:
    # Preserve order, dedupe by (file, page)
    seen = OrderedDict()
    for ch in chunks:
        key = (ch.get("source_file"), ch.get("page_number"))
        if key[0] and key[1] and key not in seen:
            seen[key] = Citation(source_file=key[0], page_number=int(key[1]))
    return list(seen.values())


async def answer_question(question: str) -> dict:
    # 1) Retrieve
    chunks = retrieve_context(question)

    if not chunks:
        logger.warning("No relevant context found. Refusing without LLM call.")
        return {
            "answer": "I don't have enough information in the provided documents to answer that.",
            "citations": [],
        }

    # 2) Build prompts
    user_prompt = build_user_prompt(question, chunks)

    # 3) Call LLM
    client = AzureDeepSeekClient()
    answer = await client.chat(SYSTEM_PROMPT, user_prompt)

    # 4) Build citations from retrieved chunks (not from model text)
    citations = _unique_citations(chunks)

    return {
        "answer": answer.strip(),
        "citations": citations,
    }
