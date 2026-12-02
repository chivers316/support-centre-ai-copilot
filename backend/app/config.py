import os
from pathlib import Path

UPLOAD_FOLDER = Path(os.getenv("UPLOAD_DIR", "uploads"))
CHROMA_PATH = os.getenv("CHROMA_PATH", "./chroma")
METRICS_DB_PATH = Path(os.getenv("METRICS_DB_PATH", "dashboard.sqlite3"))
FRONTEND_ORIGINS = [
    origin.strip()
    for origin in os.getenv(
        "FRONTEND_ORIGINS",
        "http://localhost:5173,http://127.0.0.1:5173"
    ).split(",")
    if origin.strip()
]
