# Product Requirements Document (PRD)

**Project Title:** Day 066 - AI PII Redactor in Pandas
**Category:** Python & Pandas - AI Data Engineering
**Target Audience:** Data Privacy Officers, Data Scientists.

## 1. Executive Summary & Objective
Before sharing a dataset with external vendors, it must be anonymized. The "AI PII Redactor in Pandas" scans entire dataframes for Personally Identifiable Information (Names, SSNs, Addresses) hidden inside free-text columns (like `Customer_Notes`) and replaces them with `[REDACTED]` or realistic fake data (e.g., `[FAKE_NAME]`) using an LLM.

## 2. Core Features & Capabilities
- **Regex + AI Hybrid:** Uses fast regex for obvious things (SSN, Phone) and AI for contextual PII (e.g., "My husband Dave...").
- **Column-Level Scanning:** The user specifies which columns contain free-text to be scrubbed.
- **Consistent Masking (Optional):** If "Dave" is changed to "John", ensure "Dave" is changed to "John" everywhere in the dataset to maintain referential integrity.

## 3. Technical Specifications & Architecture
- **Language:** Python 3.9+
- **Paradigm:** Pandas Transformer.
- **Argument Parsing:** `click`.
- **Dependencies:** `python-dotenv`, `openai`, `pandas`, `presidio-analyzer` (optional fallback).

### 3.1 Required Directory Structure
```text
Day_066_AI_PII_Redactor_in_Pandas/
├── Day_066_AI_PII_Redactor_in_Pandas_PRD.md
├── README.md
├── requirements.txt
├── .gitignore
├── LICENSE
├── src/
│   ├── __init__.py
│   ├── regex_scrubber.py
│   └── ai_redactor.py
└── tests/
    ├── __init__.py
    └── test_redaction.py
```

## 4. Organic Git & Anti-Bot Strategy
- **README Style:** "Data Privacy" style.
- **Commit Strategy (Backdating Script):**
  - **Commit 1:** Message: `Init PII Redactor`.
  - **Commit 2:** Message: `Add fast regex scrubber`.
  - **Commit 3:** Message: `Add contextual AI masking for free-text columns`.

## 5. Security & Edge Cases
- **Data Leakage in API:** Sending PII to an external API like OpenAI can violate GDPR/HIPAA. The tool must clearly state that for enterprise use, a local LLM or an enterprise-gated API endpoint must be used.
