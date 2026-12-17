# 🚦 Website Uptime Monitor

**Area:** IT & Operations

Checks your websites every 5 minutes and alerts Slack when one goes down, and again when it is back up. No AI, no cost.

```mermaid
flowchart LR
    A[Every 5 min] --> B[Check each site]
    B --> C{Status changed?}
    C -->|down / up again| D[Slack alert]
```

## Setup

1. In n8n: **Workflows → Import from File** and choose [`workflow.json`](workflow.json).
2. Open the **Config** node and fill in your settings (see table below).
3. Test it:

Add a URL that does not exist to `SITES`, activate the workflow and wait 5 minutes for the alert.

## Settings (Config node)

| Setting | Meaning |
|---|---|
| `SITES` | List of URLs to monitor |
| `SLACK_WEBHOOK_URL` | Slack incoming webhook URL |

## Why it matters

Every minute your shop or landing page is down costs money and trust. Paid monitoring tools do the same for 20 €+ a month.
