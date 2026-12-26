import unittest

from faq_engine import FAQEngine


class FAQEngineTests(unittest.TestCase):
    def setUp(self):
        self.engine = FAQEngine([
            {"question": "How do I install the app?", "answer": "Run pip install -r requirements.txt."},
            {"question": "How do I add FAQs?", "answer": "Edit data/faqs.json."},
        ])

    def test_returns_relevant_answer(self):
        result = self.engine.ask("How can I install this application?")
        self.assertTrue(result["matched"])
        self.assertIn("pip install", result["answer"])

    def test_empty_question_is_handled(self):
        result = self.engine.ask("   ")
        self.assertFalse(result["matched"])
        self.assertIn("enter a question", result["answer"].lower())


if __name__ == "__main__":
    unittest.main()
