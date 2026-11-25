from engineering_knowledge_assistant.ingestion.embeddings import create_embeddings
from engineering_knowledge_assistant.graphs.state import State

def embedder_node(state: State):
    embeddings = create_embeddings(state["chunks"])
    return {"embeddings": embeddings}