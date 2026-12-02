from pathlib import Path
from threading import Lock

from fastapi import APIRouter

from app.services.vector_store import count_chunks_for_documents

router = APIRouter()

UPLOAD_FOLDER = Path("uploads")

questions_asked = 0
questions_asked_lock = Lock()


def record_question():
    global questions_asked
    with questions_asked_lock:
        questions_asked += 1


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

    with questions_asked_lock:
        question_count = questions_asked

    return {
        "documents": len(documents),
        "chunks": chunk_count,
        "questionsAsked": question_count,
        "latestUpload": latest_file
    }