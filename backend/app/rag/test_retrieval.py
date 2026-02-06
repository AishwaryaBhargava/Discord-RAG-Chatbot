from app.core.logging import setup_logging
from app.core.config import settings
from app.rag.store_loader import load_index_and_metadata
from app.rag.query_embedder import embed_query
from app.rag.retriever import search_index

setup_logging()

if __name__ == "__main__":
    query = "asdfasdf"

    index, metadata = load_index_and_metadata()
    query_embedding = embed_query(query)

    results = search_index(
        index=index,
        metadata=metadata,
        query_embedding=query_embedding,
        top_k=settings.TOP_K,
    )

    print("\nTop results:\n")
    for r in results:
        print(
            f"[Rank {r['rank']}] "
            f"{r['source_file']} | page {r['page_number']} | "
            f"distance={r['distance']:.4f}"
        )
        print(r["text"][:200], "\n")
