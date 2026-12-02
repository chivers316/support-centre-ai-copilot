import os
import sys
import types
import unittest
from types import SimpleNamespace
from unittest.mock import Mock, patch

os.environ.setdefault("OPENROUTER_API_KEY", "test-key")

chromadb_stub = types.ModuleType("chromadb")
chromadb_stub.PersistentClient = Mock()
sys.modules.setdefault("chromadb", chromadb_stub)

dotenv_stub = types.ModuleType("dotenv")
dotenv_stub.load_dotenv = Mock()
sys.modules.setdefault("dotenv", dotenv_stub)

openai_stub = types.ModuleType("openai")
openai_stub.OpenAI = Mock(return_value=Mock())
sys.modules.setdefault("openai", openai_stub)

from app.services import rag_service


class AnswerSourceTests(unittest.TestCase):
    @patch.object(
        rag_service,
        "retrieve_context",
        return_value={
            "context": "A retrieved chunk that does not answer the question.",
            "source": "My Training Guide.pdf"
        }
    )
    @patch.object(rag_service.client.chat.completions, "create")
    def test_not_found_answer_hides_retrieved_source(self, create, _retrieve):
        create.return_value = SimpleNamespace(
            choices=[
                SimpleNamespace(
                    message=SimpleNamespace(
                        content=rag_service.NOT_FOUND_ANSWER
                    )
                )
            ]
        )

        result = rag_service.generate_answer("Question", ["My Training Guide.pdf"])

        self.assertEqual(result["answer"], rag_service.NOT_FOUND_ANSWER)
        self.assertIsNone(result["source"])

    @patch.object(
        rag_service,
        "retrieve_context",
        return_value={
            "context": "Relevant handbook chunk.",
            "source": "Employee Handbook.pdf"
        }
    )
    @patch.object(rag_service.client.chat.completions, "create")
    def test_answer_with_evidence_keeps_source(self, create, _retrieve):
        create.return_value = SimpleNamespace(
            choices=[
                SimpleNamespace(
                    message=SimpleNamespace(content="Employees get 25 days.")
                )
            ]
        )

        result = rag_service.generate_answer("Question", ["Employee Handbook.pdf"])

        self.assertEqual(result["source"], "Employee Handbook.pdf")

    @patch.object(
        rag_service,
        "retrieve_context",
        return_value={"context": "", "source": None}
    )
    @patch.object(rag_service.client.chat.completions, "create")
    def test_empty_context_returns_without_calling_model(self, create, _retrieve):
        result = rag_service.generate_answer("Question", [])

        self.assertEqual(result["answer"], rag_service.NOT_FOUND_ANSWER)
        self.assertIsNone(result["source"])
        create.assert_not_called()

    @patch.object(
        rag_service,
        "retrieve_context",
        return_value={"context": "", "source": None}
    )
    @patch.object(rag_service.client.chat.completions, "create")
    def test_empty_context_can_answer_from_conversation_history(
        self,
        create,
        _retrieve
    ):
        create.return_value = SimpleNamespace(
            choices=[
                SimpleNamespace(
                    message=SimpleNamespace(
                        content="You have 25 days of annual leave."
                    )
                )
            ]
        )

        result = rag_service.generate_answer(
            "How many days do I get?",
            [],
            [
                {"role": "user", "content": "What is my annual leave allowance?"},
                {
                    "role": "assistant",
                    "content": "You have 25 days of annual leave."
                }
            ]
        )

        self.assertEqual(result["answer"], "You have 25 days of annual leave.")
        self.assertIsNone(result["source"])
        create.assert_called_once()

    @patch.object(
        rag_service,
        "retrieve_context",
        return_value={"context": "Relevant context.", "source": "guide.pdf"}
    )
    @patch.object(rag_service.client.chat.completions, "create")
    def test_empty_model_answer_raises_explicit_error(self, create, _retrieve):
        create.return_value = SimpleNamespace(
            choices=[
                SimpleNamespace(
                    message=SimpleNamespace(content="  ")
                )
            ]
        )

        with self.assertRaises(rag_service.EmptyAnswerError):
            rag_service.generate_answer("Question", ["guide.pdf"])


if __name__ == "__main__":
    unittest.main()
