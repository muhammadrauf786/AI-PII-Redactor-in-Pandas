import sys
from pathlib import Path
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from regex_scrubber import scrub_regex_pii

def test_regex_pii_scrubbing():
    sample_text = "Reach me at 555-123-4567 or email john.doe@example.com. SSN: 000-12-3456."
    scrubbed = scrub_regex_pii(sample_text)
    
    assert "555-123-4567" not in scrubbed
    assert "john.doe@example.com" not in scrubbed
    assert "000-12-3456" not in scrubbed
    assert "[REDACTED_PHONE]" in scrubbed
    assert "[REDACTED_EMAIL]" in scrubbed
    assert "[REDACTED_SSN]" in scrubbed
