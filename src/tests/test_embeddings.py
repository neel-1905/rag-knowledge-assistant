from rag_knowledge_assistant.services.document_loader import load_document
from rag_knowledge_assistant.services.embedding_service import generate_embeddings
from rag_knowledge_assistant.services.text_splitter import split_documents

documents = load_document("src/uploads/sample.pdf")
chunks = split_documents(documents)

embedded_chunks = generate_embeddings(chunks)

print("Total chunks:", len(embedded_chunks))
print("Embedding dimensions:", len(embedded_chunks[0]["embedding"]))
print("Metadata:", embedded_chunks[0]["metadata"])
