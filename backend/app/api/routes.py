from fastapi import APIRouter
from app.schemas.rag import RagQueryRequest, RagQueryResponse
from app.services.rag_service import answer_question
from app.api.errors import bad_request, internal_error
from app.rag.store_health import is_store_ready
from app.schemas.feedback import FeedbackRequest
from app.services.feedback_service import save_feedback

router = APIRouter(prefix="/api")

@router.post("/rag-query", response_model=RagQueryResponse)
async def rag_query(payload: RagQueryRequest):
    if not payload.question or not payload.question.strip():
        bad_request("Question is empty")

    try:
        result = await answer_question(payload.question)
        return result
    except Exception as e:
        internal_error("RAG query failed", detail=str(e))


@router.get("/ready")
def ready():
    status = is_store_ready()
    return status

@router.post("/feedback")
def submit_feedback(payload: FeedbackRequest):
    if payload.rating < 1 or payload.rating > 5:
        bad_request("Rating must be between 1 and 5")

    save_feedback(payload.dict())
    return {"status": "feedback recorded"}
