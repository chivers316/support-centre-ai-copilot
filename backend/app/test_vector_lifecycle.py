import sys
import types
import unittest
from unittest.mock import Mock

chromadb_stub = types.ModuleType("chromadb")
chroma_client = Mock()
chroma_client.get_or_create_collection.return_value = Mock()
chromadb_stub.PersistentClient = Mock(return_value=chroma_client)
sys.modules.setdefault("chromadb", chromadb_stub)

from app.services import vector_store

vector_collection = vector_store.collection


class VectorLifecycleTests(unittest.TestCase):
    def setUp(self):
        vector_collection.reset_mock()

    def test_replace_chunks_adds_new_chunks_then_removes_old_ids(self):
        vector_collection.get.return_value = {"ids": ["old-1", "old-2"]}

        vector_store.replace_chunks("guide.pdf", ["new chunk"])

        vector_collection.add.assert_called_once()
        added = vector_collection.add.call_args.kwargs
        self.assertEqual(added["documents"], ["new chunk"])
        self.assertEqual(
            added["metadatas"],
            [{"source": "guide.pdf"}]
        )
        vector_collection.delete.assert_called_once_with(
            ids=["old-1", "old-2"]
        )

    def test_replacing_with_empty_chunks_removes_old_chunks(self):
        vector_collection.get.return_value = {"ids": ["old-1"]}

        vector_store.replace_chunks("guide.pdf", [])

        vector_collection.add.assert_not_called()
        vector_collection.delete.assert_called_once_with(ids=["old-1"])

    def test_delete_chunks_removes_source(self):
        vector_store.delete_chunks("guide.pdf")

        vector_collection.delete.assert_called_once_with(
            where={"source": "guide.pdf"}
        )

    def test_chunk_count_only_queries_live_filenames(self):
        vector_collection.get.return_value = {"ids": ["chunk-1", "chunk-2"]}

        count = vector_store.count_chunks_for_documents(["guide.pdf"])

        self.assertEqual(count, 2)
        vector_collection.get.assert_called_once_with(
            where={"source": {"$in": ["guide.pdf"]}},
            include=["metadatas"]
        )

    def test_empty_document_list_has_no_chunks(self):
        self.assertEqual(vector_store.count_chunks_for_documents([]), 0)
        vector_collection.get.assert_not_called()


if __name__ == "__main__":
    unittest.main()
