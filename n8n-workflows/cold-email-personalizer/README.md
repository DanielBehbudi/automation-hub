# ✉️ Cold Email Personalizer

**Area:** Sales

Turns a plain lead list into personalised cold emails: subject line, opening line and a short email for every contact.

```mermaid
flowchart LR
    A[Google Sheet: Leads] --> B[Claude writes personal email]
    B --> C[Google Sheet: Personalized]
```

## Setup

1. In n8n: **Workflows → Import from File** and choose [`workflow.json`](workflow.json).
2. **Claude API key** → n8n credential *Header Auth* (Name: `x-api-key`, Value: your key from console.anthropic.com) → select it in the **Claude API** node.
3. Connect your **Google Sheets** credential in the matching node.
4. Open the **Config** node and fill in your settings (see table below).
5. Test it:

Fill the `Leads` tab with a few rows and click **Execute workflow**.

## Settings (Config node)

| Setting | Meaning |
|---|---|
| `SHEET_ID` | Google Sheet ID |
| `INPUT_SHEET` | Tab with leads (columns: name, company, role, website, notes) |
| `OUTPUT_SHEET` | Tab for the results |
| `OFFER` | What you sell, in one or two sentences |
| `SENDER` | Your name and company |

## Why it matters

Personal emails get far more replies than templates, but writing them by hand takes 5 minutes each. This does 100 in a few minutes.
