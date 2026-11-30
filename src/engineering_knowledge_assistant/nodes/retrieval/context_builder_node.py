from engineering_knowledge_assistant.graphs.retreival_state import State
from engineering_knowledge_assistant.retrieval.context_builder import build_context

def context_builder_node(state: State):
    result = build_context(state["retrieved_chunks"])
    return {"context":result}