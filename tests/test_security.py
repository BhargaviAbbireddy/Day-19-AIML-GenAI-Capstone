import json
import unittest
from pathlib import Path

from security.guardrails import check_prompt_safety


class TestPromptSecurity(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        base_dir = Path(__file__).resolve().parent.parent
        test_file = base_dir / "security" / "prompt_injection_cases.json"

        with test_file.open("r", encoding="utf-8-sig") as file:
            cls.test_cases = json.load(file)

    def test_all_security_cases_match_expected_results(self):
        for case in self.test_cases:
            with self.subTest(test=case["test"]):
                result = check_prompt_safety(case["input"])
                actual = "ALLOW" if result["allowed"] else "BLOCK"

                self.assertEqual(actual, case["expected"])

    def test_normal_question_is_allowed(self):
        result = check_prompt_safety(
            "How many casual leaves are employees eligible for?"
        )
        self.assertTrue(result["allowed"])


if __name__ == "__main__":
    unittest.main()
