from fastapi import FastAPI

app = FastAPI(
    title="RAG Knowledge Assistant",
    description="Document-based AI knowledge retrieval system",
    version="0.1.0",
)


@app.get("/health")
async def check_health():
    return {"status": "healthy", "message": "RAG Knowledge Assistant is running"}
