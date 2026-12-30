from fastapi import FastAPI

from rag_knowledge_assistant.api.routes.document import router as document_router
from rag_knowledge_assistant.api.routes.question import router as question_routes

app = FastAPI(
    title="RAG Knowledge Assistant",
    description="Document-based AI knowledge retrieval system",
    version="0.1.0",
)

app.include_router(question_routes)
app.include_router(document_router)


@app.get("/health")
async def check_health():
    return {"status": "healthy", "message": "RAG Knowledge Assistant is running"}
