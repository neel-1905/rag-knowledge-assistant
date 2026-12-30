from rag_knowledge_assistant.services.llm_service import generate_answer
from rag_knowledge_assistant.services.vector_store import search_similar_chunks

question = "How many days of earned leave do employees receive annually?"

# Retrieve relevant chunks
chunks = search_similar_chunks(
    query=question,
    top_k=5,
)

# Generate answer using retrieved context
answer = generate_answer(
    question=question,
    context_chunks=chunks,
)

print("\nQuestion:", question)
print("\nAnswer:", answer)
