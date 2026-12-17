# 🕵️ Competitor Website Watch

**Area:** Marketing

Checks competitor pages (pricing, features, jobs) every day and tells you in plain words what changed and why it matters.

```mermaid
flowchart LR
    A[Daily 07:30] --> B[Fetch competitor pages]
    B --> C{Changed?}
    C -->|yes| D[Claude explains the change]
    D --> E[Slack]
```

## Setup

1. In n8n: **Workflows → Import from File** and choose [`workflow.json`](workflow.json).
2. **Claude API key** → n8n credential *Header Auth* (Name: `x-api-key`, Value: your key from console.anthropic.com) → select it in the **Claude API** node.
3. Open the **Config** node and fill in your settings (see table below).
4. Test it:

Activate the workflow. The first run stores a snapshot; from the next run on you get alerts when a page changes.

## Settings (Config node)

| Setting | Meaning |
|---|---|
| `PAGES` | List of `{ name, url }` to watch |
| `SLACK_WEBHOOK_URL` | Slack incoming webhook URL |

## Why it matters

Price changes, new features or hiring sprees of competitors are early signals. Nobody checks them manually every day.
