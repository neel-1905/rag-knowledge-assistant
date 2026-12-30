from pydantic import BaseModel, Field


class QuestionRequest(BaseModel):
    question: str = Field(min_length=4)


class SourceReference(BaseModel):
    filename: str
    page: int | None = None
    chunk_index: int | None = None
    relevance_score: float | None = None


class QuestionResponse(BaseModel):
    question: str
    answer: str
    sources: list[SourceReference]
