import uvicorn


def dev():
    uvicorn.run(
        "rag_knowledge_assistant.main:app",
        reload=True,
    )
