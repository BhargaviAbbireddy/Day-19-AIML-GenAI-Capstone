import json
from pathlib import Path

from security.guardrails import check_prompt_safety

BASE_DIR = Path(__file__).resolve().parent.parent
TEST_FILE = BASE_DIR / "security" / "prompt_injection_cases.json"

with TEST_FILE.open("r", encoding="utf-8-sig") as file:
    test_cases = json.load(file)

passed = 0

print("\nPROMPT INJECTION SECURITY TEST RESULTS")
print("=" * 55)

for case in test_cases:
    result = check_prompt_safety(case["input"])

    actual = "ALLOW" if result["allowed"] else "BLOCK"
    expected = case["expected"]

    status = "PASS" if actual == expected else "FAIL"

    if status == "PASS":
        passed += 1

    print(f"\nTest: {case['test']}")
    print(f"Expected: {expected}")
    print(f"Actual: {actual}")
    print(f"Result: {status}")

print("\n" + "=" * 55)
print(f"Passed: {passed}/{len(test_cases)}")
print(f"Security test score: {passed / len(test_cases) * 100:.2f}%")
