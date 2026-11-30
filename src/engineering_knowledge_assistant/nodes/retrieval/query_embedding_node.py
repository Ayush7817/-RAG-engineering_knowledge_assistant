from engineering_knowledge_assistant.graphs.retreival_state import State
from engineering_knowledge_assistant.retrieval.query_embedding import query_embedding

def query_embedding_node(state: State):
    result = query_embedding(state['user_query'])
    return {"embedded_query":result}