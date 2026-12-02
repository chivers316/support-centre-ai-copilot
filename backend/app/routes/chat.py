from fastapi import APIRouter
from pydantic import BaseModel, Field

from app.routes.dashboard import record_question
from app.services.rag_service import generate_answer

router = APIRouter()


class ChatRequest(BaseModel):
    question: str
    documents: list[str] | None = None
    history: list[dict[str, str]] = Field(default_factory=list)


@router.post("/chat")
def chat(request: ChatRequest):

    print("=" * 50)
    print("CHAT REQUEST")
    print("Question:", request.question)
    print("Documents:", request.documents)
    print("=" * 50)

    answer = generate_answer(
        request.question,
        request.documents,
        request.history
    )
    record_question()
    return answer