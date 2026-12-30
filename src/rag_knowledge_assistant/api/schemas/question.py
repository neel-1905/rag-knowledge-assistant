from pydantic import BaseModel, Field


class QuestionRequest(BaseModel):
    question: str = Field(min_length=4)


class QuestionResponse(BaseModel):
    question: str
    answer: str
    sources: list[str]
