from rag_knowledge_assistant.services.document_loader import load_document
from rag_knowledge_assistant.services.embedding_service import generate_embeddings
from rag_knowledge_assistant.services.text_splitter import split_documents
from rag_knowledge_assistant.services.vector_store import upsert_chunks

documents = load_document("src/uploads/sample.pdf")
chunks = split_documents(documents)
embedded_chunks = generate_embeddings(chunks)

upsert_chunks(embedded_chunks)
