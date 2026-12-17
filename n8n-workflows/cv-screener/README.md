# 🧑‍💼 AI CV Screener

**Area:** HR & Recruiting

Candidates upload their CV through a form. Claude rates it against the job profile, logs it to Google Sheets and alerts you about strong matches.

```mermaid
flowchart LR
    A[Application form + PDF] --> B[Claude rates CV vs job]
    B --> C[Google Sheet: Candidates]
    B --> D{Score ≥ 75?}
    D -->|yes| E[Slack alert]
```

## Setup

1. In n8n: **Workflows → Import from File** and choose [`workflow.json`](workflow.json).
2. **Claude API key** → n8n credential *Header Auth* (Name: `x-api-key`, Value: your key from console.anthropic.com) → select it in the **Claude API** node.
3. Connect your **Google Sheets** credential in the matching node.
4. Open the **Config** node and fill in your settings (see table below).
5. Test it:

Activate the workflow, open the form URL shown in the **Application Form** node and submit a PDF CV.

## Settings (Config node)

| Setting | Meaning |
|---|---|
| `JOBS` | Your open positions and their requirements |
| `SHEET_ID` | Google Sheet ID |
| `SHEET_NAME` | Tab, e.g. `Candidates` |
| `SLACK_WEBHOOK_URL` | Slack incoming webhook URL |

## Why it matters

Screening 200 CVs by hand takes days. This gives you a ranked shortlist with reasons, while the final decision stays with a human.
