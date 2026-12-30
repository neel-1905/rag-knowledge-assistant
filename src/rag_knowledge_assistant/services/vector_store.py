from pinecone import Pinecone, QueryResponse, ServerlessSpec

from rag_knowledge_assistant.core.config import settings
from rag_knowledge_assistant.services.embedding_service import client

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


def search_similar_chunks(query: str, top_k: int = 5) -> list[dict]:

    # Generate embedding for user query
    response = client.embeddings.create(model=settings.EMBEDDING_MODEL, input=[query])

    query_embedding = response.data[0].embedding

    index = create_index()

    results = index.query(
        vector=query_embedding,
        top_k=top_k,
        include_metadata=True,
    )

    if not isinstance(results, QueryResponse):
        raise TypeError("Unexpected Pinecone query response")

    matches = []

    for match in results.matches:
        matches.append(
            {
                "id": match.id,
                "score": match.score,
                "text": match.metadata.get("text", ""),
                "metadata": {
                    key: value for key, value in match.metadata.items() if key != "text"
                },
            }
        )

    return matches
