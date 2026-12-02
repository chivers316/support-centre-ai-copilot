from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field
from typing import Literal

from app.routes.dashboard import record_question
from app.services.rag_service import EmptyAnswerError, generate_answer

router = APIRouter()


class ChatMessage(BaseModel):
    role: Literal["user", "assistant"]
    content: str
    source: str | None = None


class ChatRequest(BaseModel):
    question: str
    documents: list[str] | None = None
    history: list[ChatMessage] = Field(default_factory=list)


@router.post("/chat")
def chat(request: ChatRequest):

    print("=" * 50)
    print("CHAT REQUEST")
    print("Question:", request.question)
    print("Documents:", request.documents)
    print("=" * 50)

    try:
        answer = generate_answer(
            request.question,
            request.documents,
            [
                message.model_dump(exclude_none=True)
                for message in request.history
            ]
        )
    except EmptyAnswerError as error:
        raise HTTPException(
            status_code=502,
            detail=str(error)
        ) from error

    record_question()
    return answer