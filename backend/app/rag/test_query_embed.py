from app.core.logging import setup_logging
from app.rag.query_embedder import embed_query

setup_logging()

if __name__ == "__main__":
    query = "What is the AI Bootcamp schedule?"
    embedding = embed_query(query)
    print("Query embedding shape:", embedding.shape)
