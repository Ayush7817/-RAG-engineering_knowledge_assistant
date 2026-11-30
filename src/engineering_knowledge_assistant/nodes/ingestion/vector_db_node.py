from engineering_knowledge_assistant.graphs.ingestion_state import State
from engineering_knowledge_assistant.ingestion.vectorDB import store_embeddings


def store_vectors(state: State):
    result = store_embeddings(
        collection_name="langgraph_docs",
        chunks=state["chunks"],
        embeddings=state["embeddings"]
    )
    return {"store_vector": result}