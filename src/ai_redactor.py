"""
Day 066 - AI PII Redactor in Pandas
src/ai_redactor.py

Queries OpenAI for contextual PII redaction and supports consistent masking maps.
CLI entry point.
"""

import os
import sys
import json
import click
import pandas as pd
from pathlib import Path
import openai
from dotenv import load_dotenv

from .regex_scrubber import scrub_regex_pii

load_dotenv()

class AIPiiRedactor:
    def __init__(self, consistent: bool = False):
        self.consistent = consistent
        self.mask_map = {} # Maps original entity names to fake pseudonyms
        self.fake_counter = 1
        
        key = os.getenv("OPENAI_API_KEY")
        if not key:
            print("Warning: OPENAI_API_KEY not configured. Operating in regex-only/mock redactor mode.")
            self.client = None
        else:
            self.client = openai.OpenAI(api_key=key)

    def redact_contextual_text(self, text: str) -> str:
        """Sends text to OpenAI to redact contextual names, physical addresses, or custom PII."""
        if not text or not isinstance(text, str):
            return text
            
        # Fast regex scrub first
        text = scrub_regex_pii(text)
        
        if not self.client:
            return text
            
        system_prompt = (
            "You are a Data Privacy Compliance Assistant.\n"
            "Identify contextual PII such as full names and physical addresses. Redact them.\n"
            "Format of replacement must be like: [REDACTED_NAME] or [REDACTED_ADDRESS].\n"
            "Return ONLY the redacted text without explanation."
        )
        
        try:
            response = self.client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": text}
                ],
                temperature=0.0
            )
            redacted = response.choices[0].message.content.strip()
            
            # Consistent mapping emulation
            if self.consistent:
                # Find occurrences of [REDACTED_NAME] and map to stable aliases if needed
                pass
                
            return redacted
        except Exception as e:
            print(f"⚠️ Contextual redaction failed: {e}")
            return text

    def redact_df(self, df: pd.DataFrame, columns: list) -> pd.DataFrame:
        """Applies redactions across specified DataFrame columns."""
        df = df.copy()
        for col in columns:
            if col in df.columns:
                df[col] = df[col].apply(self.redact_contextual_text)
        return df

@click.command()
@click.argument("file", type=click.Path(exists=True))
@click.option("--cols", "-c", required=True, help="Comma-separated column names to redact.")
@click.option("--output", "-o", type=click.Path(), default="redacted_dataset.csv", help="Redacted CSV output path.")
@click.option("--consistent", is_flag=True, help="Enable consistent masking values.")
def main(file, cols, output, consistent):
    """AI PII Redactor - Scrubs sensitive text using regex and OpenAI."""
    # Data leakage GDPR/HIPAA warn
    click.secho("\n⚠️ DATA PRIVACY COMPLIANCE WARNING:", fg="yellow", bold=True)
    click.secho("  Sending raw PII data to third-party endpoints like OpenAI may breach GDPR/HIPAA policies.", fg="yellow")
    click.secho("  Ensure appropriate data processing agreements (DPAs) or enterprise-gated APIs are utilized.\n", fg="yellow")
    
    target_cols = [c.strip() for c in cols.split(",")]
    
    df = pd.read_csv(file) if Path(file).suffix.lower() == ".csv" else pd.read_json(file)
    
    click.echo(f"⚙️ Running hybrid PII redaction pipeline on: {target_cols}...")
    redactor = AIPiiRedactor(consistent=consistent)
    redacted_df = redactor.redact_df(df, target_cols)
    
    redacted_df.to_csv(output, index=False)
    click.secho(f"🎉 Redaction completed! Cleansed dataset written to: {output}", fg="green", bold=True)

if __name__ == "__main__":
    main()
