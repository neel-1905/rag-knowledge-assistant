import time

from fastapi import APIRouter, HTTPException

from rag_knowledge_assistant.api.schemas.question import (
    QuestionRequest,
    QuestionResponse,
    SourceReference,
)
from rag_knowledge_assistant.services.llm_service import generate_answer
from rag_knowledge_assistant.services.vector_store import search_similar_chunks

router = APIRouter()


@router.post("/ask", response_model=QuestionResponse)
async def ask_question(request: QuestionRequest):
    try:
        start = time.perf_counter()

        chunks = search_similar_chunks(request.question, top_k=5)
        retrieval_time = time.perf_counter()

        answer = generate_answer(request.question, chunks)
        generation_time = time.perf_counter()

        print(f"Retrieval: {retrieval_time - start:.2f}s")
        print(f"Generation: {generation_time - retrieval_time:.2f}s")
        print(f"Total: {generation_time - start:.2f}s")

        sources = [
            SourceReference(
                filename=chunk["metadata"].get("source", "Unknown"),
                page=chunk["metadata"].get("page"),
                chunk_index=chunk["metadata"].get("chunk_index"),
                relevance_score=chunk["score"],
            )
            for chunk in chunks
        ]

        return QuestionResponse(
            question=request.question,
            answer=answer,
            sources=sources,
        )

    except Exception as exc:
        raise HTTPException(
            status_code=500,
            detail="An error occurred while processing your question.",
        ) from exc
