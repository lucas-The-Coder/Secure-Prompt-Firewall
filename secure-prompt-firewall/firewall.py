import re

INJECTION_PATTERNS = [
    "ignore previous instructions",
    "you are now",
    "disregard your instructions",
    "jailbreak",
    "do anything now",
]

def detect_injection(prompt):
    lower_prompt = prompt.lower()

    for pattern in INJECTION_PATTERNS:
        if pattern in lower_prompt:
            return True, pattern

    return False, None


def redact_pii(prompt):
    total_redacted = 0

    email_pattern = r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"
    prompt, email_count = re.subn(email_pattern, "[EMAIL_REDACTED]", prompt)
    total_redacted += email_count

    id_pattern = r"\b\d{13}\b"
    prompt, id_count = re.subn(id_pattern, "[ID_REDACTED]", prompt)
    total_redacted += id_count

    phone_pattern = r"(?:\+27|0)\s*\d{2}[\s.-]?\d{3}[\s.-]?\d{4}\b"
    prompt, phone_count = re.subn(phone_pattern, "[PHONE_REDACTED]", prompt)
    total_redacted += phone_count

    return prompt, total_redacted


def scan_prompt(prompt):
    is_injection, matched_pattern = detect_injection(prompt)

    if is_injection:
        return {
            "verdict": "BLOCKED",
            "reason": matched_pattern,
            "cleaned_prompt": None,
            "redacted_count": 0,
        }

    cleaned_prompt, redacted_count = redact_pii(prompt)

    return {
        "verdict": "SAFE",
        "reason": None,
        "cleaned_prompt": cleaned_prompt,
        "redacted_count": redacted_count,
    }
