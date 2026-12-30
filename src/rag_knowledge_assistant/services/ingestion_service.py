from pathlib import Path

from rag_knowledge_assistant.services.document_loader import load_document
from rag_knowledge_assistant.services.embedding_service import generate_embeddings
from rag_knowledge_assistant.services.text_splitter import split_documents
from rag_knowledge_assistant.services.vector_store import upsert_chunks


def ingest_document(file_path: str) -> dict:
    path = Path(file_path)

    documents = load_document(str(path))

    if not documents:
        raise ValueError("No readable content found in the document.")

    chunks = split_documents(documents)

    if not chunks:
        raise ValueError("No text chunks generated from the document.")

    embedded_chunks = generate_embeddings(chunks)

    upsert_chunks(embedded_chunks)

    return {
        "filename": path.name,
        "pages_or_sections": len(documents),
        "chunks": len(chunks),
        "vectors_stored": len(embedded_chunks),
        "status": "completed",
    }
