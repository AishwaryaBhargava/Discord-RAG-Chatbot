import json
import asyncio
from app.core.logging import setup_logging
from app.services.rag_service import answer_question

setup_logging()

def score_relevance(answer: str) -> int:
    # Human-in-the-loop placeholder
    print("\nRelevance score (1–5): ", end="")
    return int(input())

def score_faithfulness(answer: str, citations: list) -> int:
    # Faithfulness = answer supported by cited docs
    print("Faithfulness score (1–5): ", end="")
    return int(input())

async def main():
    with open("docs/eval_questions.json", "r", encoding="utf-8") as f:
        questions = json.load(f)

    results = []

    for item in questions:
        q = item["question"]
        print("\n" + "=" * 60)
        print(f"QUESTION: {q}")

        result = await answer_question(q)

        print("\nANSWER:\n")
        print(result["answer"])

        print("\nCITATIONS:")
        for c in result["citations"]:
            print(f"- {c.source_file} (p.{c.page_number})")

        relevance = score_relevance(result["answer"])
        faithfulness = score_faithfulness(result["answer"], result["citations"])

        results.append({
            "question": q,
            "relevance": relevance,
            "faithfulness": faithfulness,
            "citations": [
                {"file": c.source_file, "page": c.page_number}
                for c in result["citations"]
            ]
        })

    print("\n\nFINAL EVALUATION RESULTS\n")
    print(json.dumps(results, indent=2))

if __name__ == "__main__":
    asyncio.run(main())
