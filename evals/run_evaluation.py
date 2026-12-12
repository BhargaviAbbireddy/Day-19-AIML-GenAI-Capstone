import json
import time
from pathlib import Path

from src import rag

BASE_DIR = Path(__file__).resolve().parent.parent
QUESTIONS_FILE = BASE_DIR / "evals" / "questions.json"

with QUESTIONS_FILE.open("r", encoding="utf-8-sig") as file:
    test_cases = json.load(file)

rag.ingest()

passed = 0
total = len(test_cases)

print("\nRAG EVALUATION RESULTS")
print("=" * 50)

for case in test_cases:
    start_time = time.perf_counter()

    results = rag.retrieve(case["question"], k=3)

    latency_ms = (time.perf_counter() - start_time) * 1000

    retrieved_sources = [item["source"] for item in results]
    retrieved_text = " ".join(item["text"] for item in results).lower()

    source_found = case["expected_source"] in retrieved_sources
    keyword_found = case["expected_keyword"].lower() in retrieved_text

    status = "PASS" if source_found and keyword_found else "FAIL"

    if status == "PASS":
        passed += 1

    print(f"\nQuestion: {case['question']}")
    print(f"Expected source found: {source_found}")
    print(f"Expected keyword found: {keyword_found}")
    print(f"Latency: {latency_ms:.2f} ms")
    print(f"Result: {status}")

accuracy = (passed / total) * 100 if total else 0

print("\n" + "=" * 50)
print(f"Passed: {passed}/{total}")
print(f"Evaluation score: {accuracy:.2f}%")
print(f"Target score: 80%")
print("Overall:", "PASS" if accuracy >= 80 else "NEEDS IMPROVEMENT")
