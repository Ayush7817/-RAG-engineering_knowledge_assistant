from langchain_text_splitters import RecursiveCharacterTextSplitter

def create_chunks(documents):
    print("-"*10+"Creating Chunks"+"-"*10)
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200,
        length_function=len
    )
    chunks = text_splitter.split_documents(documents)
    print("-"*10+"Chunks Created"+"-"*10)
    return chunks