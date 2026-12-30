from openai import OpenAI

from rag_knowledge_assistant.core.config import settings

client = OpenAI(
    base_url=settings.FREELLM_BASE_URL,
    api_key=settings.FREELLM_API_KEY,
    timeout=120.0,
)


def generate_answer(question: str, context_chunks: list[dict]) -> str:

    context = "\n\n".join(
        f"""
        Source: {chunk["metadata"].get("source", "Unknown")}
        Content: {chunk["text"]}
        """
        for chunk in context_chunks
    )

    response = client.chat.completions.create(
        model=settings.LLM_MODEL,
        messages=[
            {
                "role": "system",
                "content": """
                You are a document-based AI assistant.

                Answer questions using only the provided context.
                Do not make up information or use outside knowledge.
                If the answer is not available in the context,
                clearly say that you couldn't find the information
                in the provided documents.

                Keep answers clear, accurate and concise.
                """,
            },
            {
                "role": "user",
                "content": f"""
                Context:
                {context}

                Question:
                {question}
                """,
            },
        ],
        temperature=0.2,
    )

    return response.choices[0].message.content or ""
