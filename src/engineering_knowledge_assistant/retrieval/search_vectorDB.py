from qdrant_client import QdrantClient


def search_vectorDB(query_embedding: list[float],top_k: int = 5,):
    client = QdrantClient(
        path="./vectorStore"
    )

    results = client.query_points(
        collection_name="langgraph_docs",
        query=query_embedding,
        limit=top_k,
    )

    return results.points