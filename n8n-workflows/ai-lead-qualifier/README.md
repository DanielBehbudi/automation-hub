# 🔥 AI Lead Qualifier (n8n + Claude)

Every new lead from your website form is scored by Claude in seconds. Hot leads go straight to your sales team on Slack; every lead is logged in Google Sheets.

```mermaid
flowchart LR
    A[Website form] -->|Webhook| B[Claude scores lead]
    B --> C{Hot?}
    C -->|yes| D[Slack alert to sales]
    C --> E[Google Sheets log]
```

## What it does

| Step | Node | Result |
|---|---|---|
| 1 | Webhook `POST /new-lead` | Receives name, company, email, message, budget |
| 2 | Claude (HTTP request) | Returns `score`, `tier` (hot/warm/cold), `reason`, `next_step` as strict JSON |
| 3 | Code | Merges the score with the lead data |
| 4 | IF | Routes hot leads |
| 5 | Slack + Sheets | Instant alert and a clean lead table |

## Setup

1. In n8n: **Workflows → Import from file** and choose `workflow.json`.
2. Set these environment variables for n8n:
   - `ANTHROPIC_API_KEY`
   - `SLACK_WEBHOOK_URL` (Slack incoming webhook)
   - `LEADS_SHEET_ID` (Google Sheet with a tab called `Leads`)
3. Connect your Google Sheets credential in the **Log to Google Sheets** node.
4. Activate the workflow and test it:

```bash
curl -X POST https://YOUR-N8N/webhook/new-lead \
  -H "Content-Type: application/json" \
  -d '{"name":"Anna Müller","company":"Müller Logistik GmbH","email":"anna@example.com","budget":"10k €","message":"We spend 20 hours a week copying orders from email into our ERP."}'
```

## Why it matters

Sales teams waste hours on leads that never buy. This flow answers the most important question (*who do I call first?*) automatically, around the clock.
