from engineering_knowledge_assistant.graphs.retreival_state import State
from engineering_knowledge_assistant.retrieval.answer_generation import generate_answer

def answer_generation_node(state: State):
    result = generate_answer(state["user_query"], state["context"] )
    return {"answer":result}