from typing import TypedDict
from qdrant_client.models import ScoredPoint

class State(TypedDict):
    user_query: str
    embedded_query: list[float]
    retrieved_chunks: list[ScoredPoint]
    context: str
    answer: str