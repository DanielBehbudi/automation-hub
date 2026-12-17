# 🤝 Stale Deal Follow-ups

**Area:** Sales

Every morning it finds deals nobody touched for 7+ days and drafts a fitting follow-up email for each, delivered to Slack.

```mermaid
flowchart LR
    A[Daily 08:00] --> B[Google Sheet: Deals]
    B --> C[Filter stale deals]
    C --> D[Claude drafts follow-up]
    D --> E[Slack digest]
```

## Setup

1. In n8n: **Workflows → Import from File** and choose [`workflow.json`](workflow.json).
2. **Claude API key** → n8n credential *Header Auth* (Name: `x-api-key`, Value: your key from console.anthropic.com) → select it in the **Claude API** node.
3. Connect your **Google Sheets** credential in the matching node.
4. Open the **Config** node and fill in your settings (see table below).
5. Test it:

Add a deal with a `last_contact` date older than 7 days and click **Execute workflow**.

## Settings (Config node)

| Setting | Meaning |
|---|---|
| `SHEET_ID` | Google Sheet ID |
| `SHEET_NAME` | Tab with deals (columns: deal, contact, email, stage, value, last_contact (YYYY-MM-DD), notes) |
| `STALE_DAYS` | Days without contact before a deal counts as stale |
| `SLACK_WEBHOOK_URL` | Slack incoming webhook URL |

## Why it matters

Deals rarely die because of price. They die because nobody followed up. This makes sure nothing slips through.
