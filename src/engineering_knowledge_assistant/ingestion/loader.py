from langchain_community.document_loaders import DirectoryLoader,TextLoader
from pathlib import Path

def load_documents():
    loader = DirectoryLoader(
        path="documents/langGraph",
        glob="*.md",
        loader_cls=lambda path: TextLoader(
                path,
                encoding="utf-8"
            )
    )

    documents = loader.load()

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
    return documents
