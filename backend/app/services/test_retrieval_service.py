from app.core.logging import setup_logging
from app.services.retrieval_service import retrieve_context

setup_logging()

if __name__ == "__main__":
    query = "What is the AI Bootcamp schedule?"

    results = retrieve_context(query)

    print("\nRetrieved context:\n")
    for r in results:
        print(
            f"{r['source_file']} | page {r['page_number']} | distance={r['distance']:.4f}"
        )
        print(r["text"][:200], "\n")
