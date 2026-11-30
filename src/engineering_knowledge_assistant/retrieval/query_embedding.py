from engineering_knowledge_assistant.utils.embedder import load_embedding_model

def query_embedding(text):
    embedding_model = load_embedding_model()
    embedding = embedding_model.embed_query(text)
    return embedding