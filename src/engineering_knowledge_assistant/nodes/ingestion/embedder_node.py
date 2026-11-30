from engineering_knowledge_assistant.ingestion.embeddings import create_embeddings
from engineering_knowledge_assistant.graphs.ingestion_state import State

def embedder_node(state: State):
    embeddings = create_embeddings(state["chunks"])
    return {"embeddings": embeddings}

def query_embedder_node(state: State):
    embedding = query_embedding(state[u])