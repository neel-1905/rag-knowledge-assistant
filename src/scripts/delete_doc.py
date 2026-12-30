from rag_knowledge_assistant.services.vector_store import create_index

index = create_index()

index.delete(filter={"source": "sample.pdf"})

print("Test document vectors deleted.")
