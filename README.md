# AI PII Redactor in Pandas: Personal Data, Honest Limits

A command line sketch that scrubs free text columns in a pandas table: regex first for social security numbers, emails and phone numbers, then a language model for contextual names and addresses.

Write-up with honest limits: https://muhammadrauf.com/ai-pii-redactor-in-pandas-personal-data/

## Honest scope

- Credit: regex before model so structured identifiers stay local, narrow zero temperature prompt, copied dataframe, loud GDPR and HIPAA warning before running.
- Without an API key, names and street addresses pass through untouched, verified, while the output still celebrates a cleansed dataset. The file carries no regex only marker.
- Provider failure returns the original text into the output column, verified. Model replies are never re-scrubbed or validated: a reply containing the original name, address and phone was accepted verbatim, verified. Prose wrapped and empty replies also accepted.
- Consistent masking is unimplemented: the flag block is a pass statement, mask map stays empty, counter never moves, verified. Realistic fake data and the Presidio fallback exist only in prose.
- Regex misses verified: spaced and unseparated social security numbers, payment cards, IP addresses, IBANs, passport numbers, birth dates, British phone numbers. Plus tagged email leaves the name part behind.
- Missing column ships data unredacted under a success message, verified. Numeric identifier columns never scrubbed. Duplicate rows billed and disclosed repeatedly, verified five identical rows, five calls.
- One test, three canonical shapes. Licence file was empty.

## Installation

```bash
git clone https://github.com/muhammadrauf786/AI-PII-Redactor-in-Pandas.git
cd AI-PII-Redactor-in-Pandas
pip install -r requirements.txt
# Create a .env file with OPENAI_API_KEY, then:
python -m src.ai_redactor customers.csv --cols Customer_Notes --output redacted_dataset.csv
```

## Usage

Treat the output as a proposal, not a shareable file. Diff against the original, search the output for surviving identifier shapes, and confirm the run mode before anything leaves your organisation.

## Testing

Syntax checks passed on all three Python files on 28 December 2026. Scrubber executed directly across twenty five format cases; redactor and dataframe flow executed with pandas and stubbed dependencies covering no key mode, provider failure, empty, prose wrapped and leaking replies, duplicate rows, whitespace text, missing column and numeric column. Existing test suite not run, pytest, click, model library and dotenv are not installed. No live model called.

## Build order

1. Refuse cleansed output without a key, or label degraded output in the file.
2. Fail closed on provider errors with quarantine and failure count.
3. Re-scrub and validate every model reply.
4. Implement consistent masking or remove the claim.
5. Add card, IBAN, IP, passport and birth date patterns with validators.
6. Handle spaced social security numbers and international phone formats.
7. Error loudly on missing columns, scrub numeric identifiers.
8. Cache duplicates, batch, timeout, retry, cost ceiling.
9. Configurable local or enterprise endpoint.
10. Labelled evaluation set with per entity precision and recall.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Keep failure behaviour fail closed in any change.

## License

MIT, see [LICENSE](LICENSE).
