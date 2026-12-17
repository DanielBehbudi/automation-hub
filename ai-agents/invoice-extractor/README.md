# 🧾 Invoice Extractor (Python + Claude)

Drop any number of PDF invoices into a folder and get **one clean CSV** with vendor, invoice number, dates, net/tax/gross amounts, IBAN and line items. No templates and no OCR rules: it works with any invoice layout.

```mermaid
flowchart LR
    A[PDF invoices] --> B[Claude reads the PDF]
    B --> C[Validated JSON via Pydantic]
    C --> D[invoices.csv → Excel, DATEV, Sheets]
```

## Quick start

```bash
pip install -r requirements.txt
ant auth login            # or: export ANTHROPIC_API_KEY=...
python extract.py ./my-invoices --out invoices.csv
```

```
✓ 2026-001.pdf: Office Supplies GmbH · 238.00 EUR
✓ 2026-002.pdf: Cloud Hosting AG · 59.50 EUR
Saved invoices.csv
```

## How it works

- Claude reads each PDF directly (text and layout).
- **Structured outputs** with a Pydantic model guarantee valid, typed data.
- Server-side fallbacks are enabled, so a declined request is retried automatically on a fallback model.

## Use cases

- Bookkeeping prep for the accountant
- Matching incoming invoices against bank transactions
- Feeding invoice data into Make, Zapier or n8n (wrap the script as a webhook)
