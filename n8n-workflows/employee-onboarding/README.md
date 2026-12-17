# 👋 New Employee Onboarding

**Area:** HR & Recruiting

HR fills in one form. The new hire gets a personal welcome email with a first-week plan, and the team gets a Slack announcement.

```mermaid
flowchart LR
    A[HR form] --> B[Claude writes welcome + plan]
    B --> C[Welcome email]
    B --> D[Slack announcement]
```

## Setup

1. In n8n: **Workflows → Import from File** and choose [`workflow.json`](workflow.json).
2. **Claude API key** → n8n credential *Header Auth* (Name: `x-api-key`, Value: your key from console.anthropic.com) → select it in the **Claude API** node.
3. Connect your **SMTP (your email account)** credential in the matching node.
4. Open the **Config** node and fill in your settings (see table below).
5. Test it:

Activate the workflow, open the form URL from the **New Hire Form** node and enter your own email as the new hire.

## Settings (Config node)

| Setting | Meaning |
|---|---|
| `COMPANY` | Company name |
| `FROM_EMAIL` | Sender address |
| `COMPANY_INFO` | Office address, tools, first-day info |
| `SLACK_WEBHOOK_URL` | Slack incoming webhook URL |

## Why it matters

A great first week decides whether people stay. This makes every onboarding personal and consistent without extra work for HR.
