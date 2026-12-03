# AI PII Redactor in Pandas

Anonymizes datasets by finding and removing personally identifiable information before sharing them with external vendors.

## What it does

- Scans entire dataframes for PII (names, SSNs, addresses) hidden inside free-text columns such as `Customer_Notes`
- Replaces PII with `[REDACTED]` or realistic fake data (e.g. `[FAKE_NAME]`) using an LLM
- Lets you specify which columns contain free text to scrub
- Applies consistent masking — if "Dave" becomes "John", it becomes "John" everywhere, so referential integrity is kept

## Features

- **Regex + AI hybrid:** Fast regex for obvious PII (SSN, phone) and AI for contextual PII (e.g. "My husband Dave...")
- **Column-level scanning:** Scrub only the columns you choose
- **Consistent masking:** Same value is replaced the same way across the dataset

## Tech Stack

- Python 3.9+ with Pandas
- `click` for the command-line interface
- `python-dotenv`, `openai`, `pandas`
- `presidio-analyzer` as an optional fallback

## Usage

1. Install dependencies: `pip install -r requirements.txt`
2. Point the tool at your dataset and specify the free-text columns
3. Run the redactor — PII is masked in place, ready to share safely

## Note

Sending PII to an external API can violate GDPR/HIPAA. For enterprise use, run a local LLM or an enterprise-gated API endpoint instead.

## License

MIT — see the LICENSE file.
