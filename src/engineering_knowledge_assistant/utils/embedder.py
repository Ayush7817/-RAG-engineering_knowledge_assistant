from langchain_ollama import OllamaEmbeddings

def load_embedding_model():
    return OllamaEmbeddings(model="nomic-embed-text")