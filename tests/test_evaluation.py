import json
import unittest
from pathlib import Path

from src import rag


class TestRAGEvaluation(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        base_dir = Path(__file__).resolve().parent.parent
        questions_file = base_dir / "evals" / "questions.json"

        with questions_file.open("r", encoding="utf-8-sig") as file:
            cls.test_cases = json.load(file)

        rag.ingest()

    def test_retrieval_meets_80_percent_threshold(self):
        passed = 0

        for case in self.test_cases:
            results = rag.retrieve(case["question"], k=3)

            sources = [item["source"] for item in results]
            retrieved_text = " ".join(
                item["text"] for item in results
            ).lower()

            if (
                case["expected_source"] in sources
                and case["expected_keyword"].lower() in retrieved_text
            ):
                passed += 1

        score = (passed / len(self.test_cases)) * 100
        self.assertGreaterEqual(score, 80)

    def test_all_questions_return_results(self):
        for case in self.test_cases:
            results = rag.retrieve(case["question"], k=3)
            self.assertTrue(results)


if __name__ == "__main__":
    unittest.main()
