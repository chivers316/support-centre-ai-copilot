import sqlite3
from contextlib import closing

from app.config import METRICS_DB_PATH


def _connect():
    METRICS_DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    connection = sqlite3.connect(METRICS_DB_PATH, timeout=10)
    connection.execute(
        """
        CREATE TABLE IF NOT EXISTS metrics (
            name TEXT PRIMARY KEY,
            value INTEGER NOT NULL
        )
        """
    )
    return connection


def increment_questions_asked():
    with closing(_connect()) as connection:
        connection.execute(
            """
            INSERT INTO metrics (name, value)
            VALUES ('questions_asked', 1)
            ON CONFLICT(name) DO UPDATE SET value = value + 1
            """
        )
        connection.commit()


def get_questions_asked() -> int:
    with closing(_connect()) as connection:
        row = connection.execute(
            "SELECT value FROM metrics WHERE name = 'questions_asked'"
        ).fetchone()
        return row[0] if row else 0
