import asyncio
from app.core.logging import setup_logging
from app.services.rag_service import answer_question

setup_logging()

async def main():
    question = "What is the AI Bootcamp schedule?"
    result = await answer_question(question)

    print("\nANSWER:\n")
    print(result["answer"])

    print("\nCITATIONS:\n")
    for c in result["citations"]:
        print(f"- {c.source_file} (p.{c.page_number})")

if __name__ == "__main__":
    asyncio.run(main())
