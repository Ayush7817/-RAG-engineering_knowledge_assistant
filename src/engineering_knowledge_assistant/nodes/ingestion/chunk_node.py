from engineering_knowledge_assistant.ingestion.chunks import create_chunks
from engineering_knowledge_assistant.graphs.ingestion_state import State

def chunk_node(state: State):
    result = create_chunks(state["documents"])
    return {"chunks": result}
