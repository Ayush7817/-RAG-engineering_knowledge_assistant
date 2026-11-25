
from langchain_ollama import OllamaEmbeddings

def load_embedding_model():
    return OllamaEmbeddings(model="nomic-embed-text")

def create_embeddings(chunks,batch_size=20):

    embedding_model = load_embedding_model()
    all_embeddings = []

    for i in range(0,len(chunks),batch_size):
        print(f"Processing batch {i//batch_size + 1}")

        batch = chunks[i:i + batch_size]
        texts = [chunk.page_content for chunk in batch]
        batch_embeddings = (embedding_model.embed_documents(texts))
        all_embeddings.extend(batch_embeddings)

    return all_embeddings

def query_embedding(text):
    embedding_model = load_embedding_model()
    embedding = embedding_model.embed_query(text)
    return embedding