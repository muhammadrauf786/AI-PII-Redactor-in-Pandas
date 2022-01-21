"""
Day 066 - AI PII Redactor in Pandas
src/regex_scrubber.py

Regex expressions to scrub clear PII like SSNs, phones, and emails.
"""

import re

# Regex patterns
EMAIL_REGEX = re.compile(r"[\w\.-]+@[\w\.-]+\.\w+")
PHONE_REGEX = re.compile(r"\b(?:\+?\d{1,3}[-.\s]?)?\(?\d{3}\)?[-.\s]?\d{3}[-.\s]?\d{4}\b")
SSN_REGEX = re.compile(r"\b\d{3}-\d{2}-\d{4}\b")

def scrub_regex_pii(text: str) -> str:
    """Uses fast regex substitutions to redact common PII formats."""
    if not text or not isinstance(text, str):
        return text
        
    text = SSN_REGEX.sub("[REDACTED_SSN]", text)
    text = EMAIL_REGEX.sub("[REDACTED_EMAIL]", text)
    text = PHONE_REGEX.sub("[REDACTED_PHONE]", text)
    return text
