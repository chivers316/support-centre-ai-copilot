import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from app.services import metrics_store


class MetricsStoreTests(unittest.TestCase):
    def test_question_count_persists_between_connections(self):
        with tempfile.TemporaryDirectory() as temporary_directory:
            database_path = Path(temporary_directory) / "metrics.sqlite3"
            with patch.object(metrics_store, "METRICS_DB_PATH", database_path):
                self.assertEqual(metrics_store.get_questions_asked(), 0)
                metrics_store.increment_questions_asked()
                metrics_store.increment_questions_asked()
                self.assertEqual(metrics_store.get_questions_asked(), 2)


if __name__ == "__main__":
    unittest.main()
