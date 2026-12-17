"""Invoice Extractor: turn a folder of PDF invoices into one clean CSV with Claude.

Usage:
    python extract.py ./invoices --out invoices.csv
"""

import argparse
import base64
import csv
import sys
from pathlib import Path

import anthropic
from pydantic import BaseModel

MODEL = "claude-opus-5-5"


class LineItem(BaseModel):
    description: str
    quantity: float
    unit_price: float
    total: float


class Invoice(BaseModel):
    vendor: str
    invoice_number: str
    invoice_date: str  # ISO format YYYY-MM-DD
    due_date: str  # ISO format, empty if not stated
    currency: str  # ISO code, e.g. EUR
    net_amount: float
    tax_amount: float
    gross_amount: float
    iban: str  # empty if not stated
    line_items: list[LineItem]


PROMPT = (
    "Extract the invoice data from this PDF. Use ISO dates (YYYY-MM-DD) and an "
    "ISO currency code. Use an empty string for fields that are not on the invoice. "
    "Amounts are numbers without currency symbols."
)


def extract_invoice(client: anthropic.Anthropic, pdf_path: Path) -> Invoice:
    pdf_b64 = base64.standard_b64encode(pdf_path.read_bytes()).decode("utf-8")
    response = client.beta.messages.parse(
        model=MODEL,
        max_tokens=16000,
        betas=["server-side-fallback-2026-07-01"],
        fallbacks="default",
        output_format=Invoice,
        messages=[
            {
                "role": "user",
                "content": [
                    {
                        "type": "document",
                        "source": {
                            "type": "base64",
                            "media_type": "application/pdf",
                            "data": pdf_b64,
                        },
                    },
                    {"type": "text", "text": PROMPT},
                ],
            }
        ],
    )
    if response.stop_reason == "refusal":
        raise RuntimeError(f"Claude declined to process {pdf_path.name}")
    return response.parsed_output


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("folder", type=Path, help="Folder with PDF invoices")
    parser.add_argument("--out", type=Path, default=Path("invoices.csv"))
    args = parser.parse_args()

    pdfs = sorted(args.folder.glob("*.pdf"))
    if not pdfs:
        sys.exit(f"No PDF files found in {args.folder}")

    client = anthropic.Anthropic()
    fields = [f for f in Invoice.model_fields if f != "line_items"] + ["items", "file"]

    with args.out.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        for pdf in pdfs:
            try:
                inv = extract_invoice(client, pdf)
            except (anthropic.APIStatusError, anthropic.APIConnectionError, RuntimeError) as e:
                print(f"✗ {pdf.name}: {e}")
                continue
            row = inv.model_dump(exclude={"line_items"})
            row["items"] = len(inv.line_items)
            row["file"] = pdf.name
            writer.writerow(row)
            print(f"✓ {pdf.name}: {inv.vendor} · {inv.gross_amount:.2f} {inv.currency}")

    print(f"\nSaved {args.out}")


if __name__ == "__main__":
    main()
