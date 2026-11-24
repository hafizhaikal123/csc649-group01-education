import unittest
from src import config
from src.prompt_builder import build_messages
from src.retriever import QARetriever

try:
    from app.server import app as flask_app
    HAS_FLASK = True
except ImportError:
    flask_app = None
    HAS_FLASK = False


class TestChatbotPipeline(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.retriever = QARetriever(config.DATASET_PATH)

    def test_dataset_has_at_least_30_pairs(self):
        self.assertGreaterEqual(len(self.retriever.records), 30)

    def test_python_list_tuple_retrieval(self):
        hits = self.retriever.retrieve("difference between list and tuple in python")
        self.assertTrue(len(hits) >= 1)
        self.assertIn("list", hits[0]["question"].lower())
        self.assertIn("tuple", hits[0]["question"].lower())

    def test_sql_join_retrieval(self):
        hits = self.retriever.retrieve("INNER JOIN vs LEFT JOIN in SQL")
        self.assertTrue(len(hits) >= 1)
        self.assertIn("join", hits[0]["question"].lower())

    def test_out_of_domain_returns_no_hits(self):
        hits = self.retriever.retrieve("Can you give me a recipe for nasi lemak?")
        self.assertEqual(len(hits), 0)

    def test_prompt_injects_retrieved_context(self):
        hits = self.retriever.retrieve("binary search python")
        msgs = build_messages("How does binary search work?", hits)
        self.assertEqual(msgs[0]["role"], "system")
        self.assertIn("Reference 1", msgs[-1]["content"])

    @unittest.skipUnless(HAS_FLASK, "flask is not installed in this environment")
    def test_flask_index_and_validation(self):
        client = flask_app.test_client()
        res_home = client.get("/")
        self.assertEqual(res_home.status_code, 200)
        res_empty = client.post("/api/chat", json={"question": ""})
        self.assertEqual(res_empty.status_code, 400)


if __name__ == "__main__":
    unittest.main()
