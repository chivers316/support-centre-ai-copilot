import chromadb
import uuid
from threading import Lock

from app.config import CHROMA_PATH

client = chromadb.PersistentClient(
    path=CHROMA_PATH
)

collection = client.get_or_create_collection(
    name="documents"
)

collection_lock = Lock()


def _chunk_data(filename: str, chunks: list[str]):
    return {
        "ids": [str(uuid.uuid4()) for _ in chunks],
        "documents": chunks,
        "metadatas": [{"source": filename} for _ in chunks]
    }


def add_chunks(
    filename: str,
    chunks: list[str]
):
    if not chunks:
        return

    with collection_lock:
        collection.add(**_chunk_data(filename, chunks))


def replace_chunks(filename: str, chunks: list[str]):
    with collection_lock:
        existing_ids = collection.get(
            where={"source": filename},
            include=["metadatas"]
        )["ids"]

        if chunks:
            collection.add(**_chunk_data(filename, chunks))

        if existing_ids:
            collection.delete(ids=existing_ids)


def delete_chunks(filename: str):
    with collection_lock:
        collection.delete(where={"source": filename})


def count_chunks_for_documents(filenames: list[str]) -> int:
    if not filenames:
        return 0

    chunks = collection.get(
        where={"source": {"$in": filenames}},
        include=["metadatas"]
    )
    return len(chunks["ids"])