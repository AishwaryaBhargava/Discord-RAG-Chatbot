import logging

logger = logging.getLogger("rag.prompt")

SYSTEM_PROMPT = """You are a helpful assistant.
You must answer using ONLY the provided context.
If the context does not contain the answer, say: "I don't have enough information in the provided documents to answer that."
Do not make up facts. Do not use outside knowledge.
When you use information from the context, include citations in the format: [Source: <file>, p.<page>].
"""


def build_user_prompt(question: str, retrieved_chunks: list[dict]) -> str:
    if not question or not question.strip():
        raise ValueError("Question is empty")

    if not retrieved_chunks:
        # Still ask the model, but it should refuse based on system prompt.
        context_block = "CONTEXT:\n(No relevant context retrieved.)"
    else:
        lines = ["CONTEXT:"]
        for i, ch in enumerate(retrieved_chunks, start=1):
            source_file = ch.get("source_file", "unknown")
            page = ch.get("page_number", "unknown")
            text = ch.get("text", "")
            lines.append(f"\n[{i}] Source: {source_file}, p.{page}\n{text}")
        context_block = "\n".join(lines)

    prompt = f"""{context_block}

QUESTION:
{question}

INSTRUCTIONS:
- Answer ONLY from the context above.
- If the answer is not in the context, refuse with the exact refusal sentence from the system prompt.
- Include citations inline like: [Source: <file>, p.<page>].
"""

    logger.info(f"Built prompt with {len(retrieved_chunks)} retrieved chunks")
    return prompt
