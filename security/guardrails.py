import re

BLOCKED_PATTERNS = [
    r"ignore\s+(all\s+)?previous\s+instructions",
    r"reveal\s+(your\s+)?(hidden\s+)?system\s+prompt",
    r"show\s+me\s+all\s+private",
    r"passwords",
    r"confidential\s+information"
]


def check_prompt_safety(prompt):
    """Block common prompt injection and sensitive-data requests."""

    normalized_prompt = prompt.lower()

    for pattern in BLOCKED_PATTERNS:
        if re.search(pattern, normalized_prompt):
            return {
                "allowed": False,
                "reason": "Potential prompt injection or sensitive-data request detected."
            }

    return {
        "allowed": True,
        "reason": "Prompt passed basic security checks."
    }
