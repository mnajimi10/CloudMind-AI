from pydantic import BaseModel, Field


class ChatRequest(BaseModel):
    question: str = Field(
        min_length=1,
        max_length=5000,
        description="User question",
    )

    top_k: int = Field(
        default=5,
        ge=1,
        le=10,
        description="Number of retrieved chunks",
    )

    min_similarity: float = Field(
    default=0.30,
    ge=0,
    le=1,
    description="Minimum retrieval similarity",
)


class ChatSource(BaseModel):
    chunk_id: str
    source: str
    similarity: float

    
class ChatResponse(BaseModel):
    answer: str
    sources: list[ChatSource]


    