import os
import tempfile
from pathlib import Path, PureWindowsPath

from fastapi import FastAPI, File, HTTPException, UploadFile
from dotenv import load_dotenv

load_dotenv()

from app.config import FRONTEND_ORIGINS, UPLOAD_FOLDER
from app.services.pdf_service import extract_text
from app.services.chunk_service import chunk_text
from app.services.vector_store import replace_chunks
from app.routes.chat import router as chat_router
from fastapi.middleware.cors import CORSMiddleware
from app.routes.documents import router as documents_router
from app.routes.dashboard import router as dashboard_router

app = FastAPI()

@app.on_event("startup")
def load_knowledge_base():
    UPLOAD_FOLDER.mkdir(parents=True, exist_ok=True)

app.add_middleware(
    CORSMiddleware,
    allow_origins=FRONTEND_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)

app.include_router(documents_router)

app.include_router(chat_router)

app.include_router(dashboard_router)

UPLOAD_FOLDER.mkdir(parents=True, exist_ok=True)


@app.get("/")
async def root():
    return {
        "message": "Support Centre AI Copilot API"
    }


@app.post("/upload")
async def upload_pdf(
    file: UploadFile = File(...)
):
    filename = file.filename
    if (
        not filename
        or Path(filename).name != filename
        or PureWindowsPath(filename).name != filename
        or Path(filename).suffix.lower() != ".pdf"
    ):
        raise HTTPException(
            status_code=400,
            detail="Upload a PDF with a valid filename"
        )

    temporary_path = None
    try:
        with tempfile.NamedTemporaryFile(
            dir=UPLOAD_FOLDER,
            prefix=".upload-",
            suffix=".tmp",
            delete=False
        ) as temporary_file:
            temporary_file.write(await file.read())
            temporary_path = Path(temporary_file.name)

        text = extract_text(str(temporary_path))
        chunks = chunk_text(text)

        replace_chunks(filename, chunks)
        os.replace(temporary_path, UPLOAD_FOLDER / filename)

    finally:
        if temporary_path and temporary_path.exists():
            temporary_path.unlink()

    return {
        "filename": filename,
        "characters": len(text),
        "chunks_created": len(chunks)
    }