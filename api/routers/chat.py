import logging

from fastapi import APIRouter, HTTPException

from api.schemas.chat import ChatRequest, ChatResponse
from rag.pipeline import RAGPipeline

logger = logging.getLogger(__name__)

router = APIRouter(
    prefix="/api/v1/chat",
    tags=["Chat"],
)

rag_pipeline = RAGPipeline(
    knowledge_base_path="data/knowledge_base",
)


@router.post("", response_model=ChatResponse)
def chat(request: ChatRequest):

    try:
        result = rag_pipeline.answer(
            query=request.question,
            top_k=request.top_k,
            min_similarity=request.min_similarity,
        )

        return ChatResponse(
            answer=result["answer"],
            sources=result["sources"],
        )

    except ValueError as exc:
        raise HTTPException(
            status_code=400,
            detail=str(exc),
        )

    except Exception:
        logger.exception("RAG generation failed")

        raise HTTPException(
            status_code=503,
            detail="The AI assistant is temporarily unavailable.",
        )