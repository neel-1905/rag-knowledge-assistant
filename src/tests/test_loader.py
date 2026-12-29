from rag_knowledge_assistant.services.document_loader import load_document

documents = load_document("src/uploads/sample.pdf")

for document in documents:
    print(document["metadata"])
    print(document["text"][:300])
