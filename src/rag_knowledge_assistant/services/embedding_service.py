from openai import OpenAI

from rag_knowledge_assistant.core.config import settings

client = OpenAI(
    base_url=settings.FREELLM_BASE_URL,
    api_key=settings.FREELLM_API_KEY,
    timeout=120.0,
)


def generate_embeddings(
    chunks: list[dict],
    batch_size: int = 50,
) -> list[dict]:
    results = []

    for start in range(0, len(chunks), batch_size):
        batch = chunks[start : start + batch_size]
        texts = [chunk["text"] for chunk in batch]

        response = client.embeddings.create(model=settings.EMBEDDING_MODEL, input=texts)

        for chunk, embedding_data in zip(batch, response.data, strict=True):
            results.append({**chunk, "embedding": embedding_data.embedding})

    return results
