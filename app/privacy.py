import re

EMAIL_PATTERN = re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b")
PHONE_PATTERN = re.compile(r"(?<!\w)(?:\+?\d[\d\s\-().]{6,}\d)(?!\w)")


def mask_pii(text: str) -> str:
    masked = EMAIL_PATTERN.sub("[REDACTED_EMAIL]", text)
    masked = PHONE_PATTERN.sub("[REDACTED_PHONE]", masked)
    return masked