from rag_knowledge_assistant.services.document_loader import load_document
from rag_knowledge_assistant.services.text_splitter import split_documents

documents = load_document("src/uploads/sample.pdf")

chunks = split_documents(documents)

print(f"Total documents/pages: {len(documents)}")
print(f"Total chunks: {len(chunks)}")

for chunk in chunks[:3]:
    print("\nMetadata:", chunk["metadata"])
    print("Content:", chunk["text"])
