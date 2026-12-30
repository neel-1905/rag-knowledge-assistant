from pathlib import Path

from rag_knowledge_assistant.services.document_loader import load_document
from rag_knowledge_assistant.services.embedding_service import generate_embeddings
from rag_knowledge_assistant.services.text_splitter import split_documents
from rag_knowledge_assistant.services.vector_store import upsert_chunks

UPLOAD_DIR = Path("src/uploads")

SUPPORTED_EXTENSIONS = {".pdf", ".docx", ".txt", ".md"}

all_chunks = []

# Process every supported document
for file_path in UPLOAD_DIR.iterdir():
    if file_path.suffix.lower() not in SUPPORTED_EXTENSIONS:
        continue

    print(f"\nProcessing: {file_path.name}")

    documents = load_document(str(file_path))

    chunks = split_documents(documents)

    all_chunks.extend(chunks)

    print(f"Chunks generated: {len(chunks)}")


# Generate embeddings for all chunks
print("\nGenerating embeddings...")

embedded_chunks = generate_embeddings(all_chunks)
print(f"Total embeddings generated: {len(embedded_chunks)}")

# Store everything in Pinecone
print("\nStoring vectors in Pinecone...")
upsert_chunks(embedded_chunks)
print("\nDocument ingestion completed!")
