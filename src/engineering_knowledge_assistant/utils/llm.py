from langchain_ollama import ChatOllama


def load_llm():
    return ChatOllama(
        model="qwen3.5:4b",
        temperature=0
    )