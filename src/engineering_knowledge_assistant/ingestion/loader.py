from langchain_community.document_loaders import DirectoryLoader,TextLoader
from pathlib import Path

def load_documents():
    print("-"*10+"Loading Documents"+"-"*10)
    loader = DirectoryLoader(
        path="documents/langGraph",
        glob="*.md",
        loader_cls=lambda path: TextLoader(
                path,
                encoding="utf-8"
            )
    )

    documents = loader.load()
    print("-"*10+"Loading Complete"+"-"*10)

    print("-"*10+"Adding Meta Data"+"-"*10)
    
    for doc in documents:
        source_path = doc.metadata.get(
            "source",
            ""
        )

        doc.metadata["filename"] = (
            Path(source_path).name
        )

        doc.metadata["category"] = (
            "langgraph"
        )
    print("-"*10+"Meta Data Added"+"-"*10)
    return documents
