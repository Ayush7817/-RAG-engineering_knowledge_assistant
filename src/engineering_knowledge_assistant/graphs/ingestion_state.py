from typing import TypedDict
from langchain_core.documents import Document

class State(TypedDict):
    documents: list[Document]
    chunks: list[Document]
    embeddings: list[list[float]]
    store_vector: bool