from engineering_knowledge_assistant.utils.embedder import load_embedding_model

def create_embeddings(chunks,batch_size=20):

    print("-"*10+"Start Embedding Docs"+"-"*10)
    embedding_model = load_embedding_model()
    all_embeddings = []

    for i in range(0,len(chunks),batch_size):
        print(f"Processing batch {i//batch_size + 1}")

        batch = chunks[i:i + batch_size]
        texts = [chunk.page_content for chunk in batch]
        batch_embeddings = (embedding_model.embed_documents(texts))
        all_embeddings.extend(batch_embeddings)
    
    print("-"*10+"Embedding Done"+"-"*10)
    return all_embeddings

