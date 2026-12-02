from pathlib import Path
from pathlib import PureWindowsPath

from fastapi import APIRouter, HTTPException

from app.config import UPLOAD_FOLDER
from app.services.vector_store import delete_chunks

router = APIRouter()


@router.get("/documents")
def get_documents():

    files = []

    if UPLOAD_FOLDER.exists():

        for file in UPLOAD_FOLDER.glob("*.pdf"):

            files.append(file.name)

    return {
        "documents": sorted(files)
    }


@router.delete("/documents/{filename}")
def delete_document(filename: str):

    if (
        not filename
        or Path(filename).name != filename
        or PureWindowsPath(filename).name != filename
        or Path(filename).suffix.lower() != ".pdf"
    ):
        raise HTTPException(
            status_code=400,
            detail="Invalid PDF filename"
        )

    file_path = UPLOAD_FOLDER / filename

    if not file_path.is_file():

        raise HTTPException(
            status_code=404,
            detail="Document not found"
        )

    delete_chunks(filename)
    file_path.unlink()

    return {
        "message": f"{filename} deleted"
    }