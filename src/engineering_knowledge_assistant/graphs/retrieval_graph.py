from langgraph.graph import StateGraph, START, END
from engineering_knowledge_assistant.graphs.retreival_state import State
from engineering_knowledge_assistant.nodes.retrieval.query_embedding_node import query_embedding_node
from engineering_knowledge_assistant.nodes.retrieval.search_vectorDB_node import search_vectorDB_node
from engineering_knowledge_assistant.nodes.retrieval.context_builder_node import context_builder_node
from engineering_knowledge_assistant.nodes.retrieval.answer_generation_node import answer_generation_node
from engineering_knowledge_assistant.nodes.retrieval.answer_node import answer_node

builder = StateGraph(State)

builder.add_node("query_embedding",query_embedding_node)
builder.add_node("search_vectorDB",search_vectorDB_node)
builder.add_node("context_builder",context_builder_node)
builder.add_node("answer_generation",answer_generation_node)
builder.add_node("answer_node",answer_node)

builder.add_edge(START, "query_embedding")
builder.add_edge("query_embedding","search_vectorDB")
builder.add_edge("search_vectorDB","context_builder")
builder.add_edge("context_builder","answer_generation")
builder.add_edge("answer_generation","answer_node")
builder.add_edge("answer_node", END)


graph = builder.compile()

graph.invoke(
    {
        "user_query" : "How can I build a frontend that visualizes the execution of a LangGraph workflow in real time?"
    }
)
