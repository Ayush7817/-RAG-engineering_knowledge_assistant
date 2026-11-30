from qdrant_client import QdrantClient
from qdrant_client.models import PointStruct


def get_qdrant_client():

    return QdrantClient(
        path="vectorStore"
    )

from qdrant_client.models import (
    Distance,
    VectorParams,
)


def create_collection(
    client,
    collection_name: str,
):
    client.recreate_collection(
        collection_name=collection_name,
        vectors_config=VectorParams(
            size=768,
            distance=Distance.COSINE,
        ),
    )



def store_embeddings(
    collection_name,
    chunks,
    embeddings,
):
    client = get_qdrant_client();
    create_collection(client=client,collection_name=collection_name,)
    
    points = []

    print("-"*10+"Storing in VectorDb"+"-"*10)
    for idx, (chunk, vector) in enumerate(
        zip(chunks, embeddings)
    ):
        points.append(
            PointStruct(
                id=idx,

                vector=vector,

                payload={
                    "text": chunk.page_content,

                    "source":
                    chunk.metadata.get(
                        "source",
                        ""
                    ),
                },
            )
        )

    client.upsert(
        collection_name=collection_name,
        points=points,
    )
    print("-"*10+"Storing Complete"+"-"*10)
    return True