from engineering_knowledge_assistant.ingestion.loader import load_documents
from engineering_knowledge_assistant.graphs.state import State

def loader_node(state: State):
    documents = load_documents()
    return {"documents": documents}