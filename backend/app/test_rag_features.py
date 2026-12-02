import os
import unittest
from types import SimpleNamespace
from unittest.mock import patch

os.environ.setdefault("OPENROUTER_API_KEY", "test-key")

from app.services import rag_service


class RagFeatureTests(unittest.TestCase):
    def setUp(self):
        self.query_result = {
            "documents": [["handbook chunk", "security chunk"]],
            "metadatas": [
                [{"source": "handbook.pdf"}, {"source": "security.pdf"}]
            ]
        }

    @patch.object(rag_service.collection, "query")
    def test_selected_documents_filter_retrieved_chunks(self, query):
        query.return_value = self.query_result

        result = rag_service.retrieve_context(
            "question",
            ["security.pdf"]
        )

        self.assertEqual(result["context"], "security chunk")
        self.assertEqual(result["source"], "security.pdf")

    @patch.object(rag_service.collection, "query")
    def test_empty_selection_returns_no_document_context(self, query):
        query.return_value = self.query_result

        result = rag_service.retrieve_context("question", [])

        self.assertEqual(result, {"context": "", "source": None})

    @patch.object(rag_service.collection, "query")
    @patch.object(rag_service.client.chat.completions, "create")
    def test_follow_up_context_is_used_for_retrieval(self, create, query):
        query.return_value = self.query_result
        create.return_value = SimpleNamespace(
            choices=[
                SimpleNamespace(
                    message=SimpleNamespace(content="answer")
                )
            ]
        )

        rag_service.generate_answer(
            "Can I carry any forward?",
            ["handbook.pdf"],
            [{"role": "user", "content": "How many annual leave days?"}]
        )

        self.assertEqual(
            query.call_args.kwargs["query_texts"],
            ["How many annual leave days?\nCan I carry any forward?"]
        )


if __name__ == "__main__":
    unittest.main()
