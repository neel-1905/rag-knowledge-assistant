from rag_knowledge_assistant.services.vector_store import search_similar_chunks

query = "How many days of earned leave do employees receive annually?"

results = search_similar_chunks(query, top_k=5)

for result in results:
    print("\nScore:", result["score"])
    print("Source:", result["metadata"].get("source"))
    print("Text:", result["text"])
