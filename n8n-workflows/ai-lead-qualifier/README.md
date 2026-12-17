# 🔥 AI Lead Qualifier

**Area:** Sales

Claude scores every new lead in seconds. Hot leads go straight to sales on Slack, every lead is logged in Google Sheets.

```mermaid
flowchart LR
    A[Website form] -->|Webhook| B[Claude scores lead]
    B --> C{Hot?}
    C -->|yes| D[Slack alert]
    C --> E[Google Sheets log]
```

## Setup

1. In n8n: **Workflows → Import from File** and choose [`workflow.json`](workflow.json).
2. **Claude API key** → n8n credential *Header Auth* (Name: `x-api-key`, Value: your key from console.anthropic.com) → select it in the **Claude API** node.
3. Connect your **Google Sheets** credential in the matching node.
4. Open the **Config** node and fill in your settings (see table below).
5. Test it:

```bash
curl -X POST https://YOUR-N8N/webhook/new-lead \
  -H "Content-Type: application/json" \
  -d '{"name":"Anna Müller","company":"Müller Logistik GmbH","email":"anna@example.com","budget":"10k €","message":"We spend 20 hours a week copying orders from email into our ERP."}'
```

## Settings (Config node)

| Setting | Meaning |
|---|---|
| `SLACK_WEBHOOK_URL` | Slack incoming webhook for the sales channel |
| `SHEET_ID` | Google Sheet ID |
| `SHEET_NAME` | Tab name, e.g. `Leads` |
| `ICP` | Your ideal customer in one sentence |

## Why it matters

Sales teams waste hours on leads that never buy. This flow answers *who do I call first?* automatically, around the clock.
