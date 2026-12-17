# ⭐ Google Review Responder

**Area:** Marketing

New customer reviews get a thoughtful, on-brand reply draft. Negative reviews are flagged for the team.

```mermaid
flowchart LR
    A[New review] --> B[Claude: sentiment + reply]
    B --> C[Slack: draft for approval]
```

## Setup

1. In n8n: **Workflows → Import from File** and choose [`workflow.json`](workflow.json).
2. **Claude API key** → n8n credential *Header Auth* (Name: `x-api-key`, Value: your key from console.anthropic.com) → select it in the **Claude API** node.
3. Open the **Config** node and fill in your settings (see table below).
4. Test it:

```bash
curl -X POST https://YOUR-N8N/webhook/new-review \
  -H "Content-Type: application/json" \
  -d '{"platform":"Google","author":"Max","rating":2,"text":"Food was good but we waited 50 minutes."}'
```

## Settings (Config node)

| Setting | Meaning |
|---|---|
| `BUSINESS_NAME` | Your business name |
| `TONE` | Reply tone |
| `SLACK_WEBHOOK_URL` | Slack incoming webhook URL |

## Why it matters

Answering every review improves ranking and trust, yet most businesses skip it. Connect it to your review tool (e.g. via Zapier, Make or an API) and never miss one.
