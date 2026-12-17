# 🧾 Receipt Scanner (Telegram)

**Area:** Finance

Snap a photo of a receipt in Telegram; Claude reads merchant, date, amount, VAT and category and logs it to Google Sheets.

```mermaid
flowchart LR
    A[Photo in Telegram] --> B[Claude reads receipt]
    B --> C[Google Sheet: Expenses]
    B --> D[Telegram confirmation]
```

## Setup

1. In n8n: **Workflows → Import from File** and choose [`workflow.json`](workflow.json).
2. **Claude API key** → n8n credential *Header Auth* (Name: `x-api-key`, Value: your key from console.anthropic.com) → select it in the **Claude API** node.
3. Connect your **Telegram bot (create one with @BotFather)** credential in the matching node.
4. Connect your **Google Sheets** credential in the matching node.
5. Open the **Config** node and fill in your settings (see table below).
6. Test it:

Activate the workflow and send a photo of a receipt to your bot.

## Settings (Config node)

| Setting | Meaning |
|---|---|
| `SHEET_ID` | Google Sheet ID |
| `SHEET_NAME` | Tab, e.g. `Expenses` |

## Why it matters

Collecting receipts for the accountant is everyone's least favourite job. Now it takes one photo.
