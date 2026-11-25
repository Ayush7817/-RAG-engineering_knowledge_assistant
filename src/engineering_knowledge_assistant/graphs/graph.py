from langgraph.graph import StateGraph, START, END
from engineering_knowledge_assistant.graphs.state import State
from engineering_knowledge_assistant.nodes.loader_node import loader_node
from engineering_knowledge_assistant.nodes.chunk_node import chunk_node
from engineering_knowledge_assistant.nodes.embedder_node import embedder_node

builder = StateGraph(State)

builder.add_node("loader",loader_node)
builder.add_node("chunks",chunk_node)
builder.add_node("embedder",embedder_node)

builder.add_edge(START,"loader")
builder.add_edge("loader","chunks")
builder.add_edge("chunks","embedder")
builder.add_edge("embedder",END)

graph = builder.compile()

graph.invoke({})