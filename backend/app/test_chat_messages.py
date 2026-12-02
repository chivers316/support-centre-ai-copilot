import sys
import types
import unittest
from unittest.mock import Mock

chromadb_stub = types.ModuleType("chromadb")
chromadb_stub.PersistentClient = Mock()
sys.modules.setdefault("chromadb", chromadb_stub)

dotenv_stub = types.ModuleType("dotenv")
dotenv_stub.load_dotenv = Mock()
sys.modules.setdefault("dotenv", dotenv_stub)

openai_stub = types.ModuleType("openai")
openai_stub.OpenAI = Mock(return_value=Mock())
sys.modules.setdefault("openai", openai_stub)

from app.routes.chat import ChatRequest


class ChatMessageValidationTests(unittest.TestCase):
    def test_history_accepts_null_source(self):
        request = ChatRequest.model_validate({
            "question": "Is MFA mandatory?",
            "documents": ["IT Security Policy.pdf"],
            "history": [
                {
                    "role": "assistant",
                    "content": "I couldn't find that information.",
                    "source": None
                }
            ]
        })

        self.assertIsNone(request.history[0].source)


if __name__ == "__main__":
    unittest.main()
