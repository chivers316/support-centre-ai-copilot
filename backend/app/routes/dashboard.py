from fastapi import APIRouter

from app.config import UPLOAD_FOLDER
from app.services.metrics_store import (
    get_questions_asked,
    increment_questions_asked
)
from app.services.vector_store import count_chunks_for_documents

router = APIRouter()


def record_question():
    increment_questions_asked()


@router.get("/dashboard")
def dashboard():

    documents = list(
        UPLOAD_FOLDER.glob("*.pdf")
    )

    chunk_count = count_chunks_for_documents(
        [document.name for document in documents]
    )

    latest_file = None

    if documents:

        latest_file = max(
            documents,
            key=lambda f: f.stat().st_mtime
        ).name

    return {
        "documents": len(documents),
        "chunks": chunk_count,
        "questionsAsked": get_questions_asked(),
        "latestUpload": latest_file
    }