from pinecone import Pinecone, ServerlessSpec

from rag_knowledge_assistant.core.config import settings

pc = Pinecone(api_key=settings.PINECONE_API_KEY)


def create_index():
    existing_indexes = pc.list_indexes().names()

    if settings.PINECONE_INDEX_NAME not in existing_indexes:
        pc.create_index(
            name=settings.PINECONE_INDEX_NAME,
            dimension=3072,
            metric="cosine",
            spec=ServerlessSpec(cloud="aws", region="us-east-1"),
        )

    return pc.Index(settings.PINECONE_INDEX_NAME)


def upsert_chunks(chunks: list[dict]) -> None:
    index = create_index()

    vectors = []

    for chunk in chunks:
        metadata = {**chunk["metadata"], "text": chunk["text"]}

        vectors.append(
            {
                "id": f"{chunk['metadata']['source']}-{chunk['metadata']['chunk_index']}",
                "values": chunk["embedding"],
                "metadata": metadata,
            }
        )

    if vectors:
        index.upsert(vectors=vectors)

    print(f"Successfully stored {len(vectors)} vectors in Pinecone.")
