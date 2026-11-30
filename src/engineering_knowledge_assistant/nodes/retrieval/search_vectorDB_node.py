from engineering_knowledge_assistant.graphs.retreival_state import State
from engineering_knowledge_assistant.retrieval.search_vectorDB import search_vectorDB

def search_vectorDB_node(state: State):
    result = search_vectorDB(state['embedded_query'])
    return {"retrieved_chunks" : result}