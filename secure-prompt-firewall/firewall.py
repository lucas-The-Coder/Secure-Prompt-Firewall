# firewall.py
# Secure Prompt Firewall - core logic
# This file checks prompts before they go to an AI model

# SECTION 1: IMPORTS
# You will need:
# re for pattern matching

# SECTION 2: INJECTION PATTERNS
# Create a list called INJECTION_PATTERNS
# Put common injection phrases in here, lower case
# Examples to include:
# "ignore previous instructions"
# "you are now"
# "disregard your instructions"
# "jailbreak"
# "do anything now"

# SECTION 3: PII PATTERNS
# Create patterns for things to redact
# Email pattern
# Phone pattern - like 082 123 4567
# ID number pattern - 13 digits

import re

INJECTION_PATTERNS = [
    "ignore previous instructions",
    "you are now",
    "disregard your instructions",
    "jailbreak",
    "do anything now",
]

# FUNCTION 1: detect_injection
# def detect_injection(prompt):
#   Takes one prompt string
#   Lowercases the prompt for checking
#   Loops through INJECTION_PATTERNS
#   If a pattern is found, return True and the pattern that matched
#   If nothing is found, return False and None


def detect_injection(prompt):
    lower_prompt = prompt.lower()

    for pattern in INJECTION_PATTERNS:
        if pattern in lower_prompt:
            return True, pattern

    return False, None


# FUNCTION 2: redact_pii
# def redact_pii(prompt):
#   Takes one prompt string
#   Uses regex to find emails and replaces with [EMAIL_REDACTED]
#   Uses regex to find phone numbers and replaces with [PHONE_REDACTED]
#   Uses regex to find ID numbers and replaces with [ID_REDACTED]
#   Returns the cleaned prompt and a count of how many things were redacted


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


# FUNCTION 3: scan_prompt
# def scan_prompt(prompt):
#   Takes one prompt string
#   Calls detect_injection first
#   If injection found, return a dict with verdict = "BLOCKED"
#   If no injection, calls redact_pii
#   Returns a dict with verdict = "SAFE", cleaned_prompt, and redacted_count
#   The dict is what main.py will use later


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
