# 📦 Order → Invoice Email

**Area:** E-Commerce

Receives new orders by webhook (Shopify, WooCommerce, any shop), logs them in Google Sheets and sends the customer a clean order confirmation with invoice details.

```mermaid
flowchart LR
    A[New order webhook] --> B[Normalise order]
    B --> C[Google Sheet: Orders]
    B --> D[Confirmation email]
```

## Setup

1. In n8n: **Workflows → Import from File** and choose [`workflow.json`](workflow.json).
2. Connect your **Google Sheets** credential in the matching node.
3. Connect your **SMTP (your email account)** credential in the matching node.
4. Open the **Config** node and fill in your settings (see table below).
5. Test it:

```bash
curl -X POST https://YOUR-N8N/webhook/new-order \
  -H "Content-Type: application/json" \
  -d '{"order_id":"1001","customer":{"name":"Anna Müller","email":"you@example.com"},"items":[{"name":"Desk Lamp","qty":2,"price":39.9}]}'
```

## Settings (Config node)

| Setting | Meaning |
|---|---|
| `SHEET_ID` | Google Sheet ID |
| `SHEET_NAME` | Tab, e.g. `Orders` |
| `FROM_EMAIL` | Sender address |
| `COMPANY` | Company details for the email footer |
| `VAT_RATE` | VAT rate, e.g. 0.19 |

## Why it matters

Small shops often copy orders into spreadsheets by hand. This keeps a clean order log and a professional confirmation without extra apps.
