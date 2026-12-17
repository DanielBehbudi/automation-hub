# 🎫 Support Email Router

**Area:** Customer Support

Reads incoming support emails, classifies them (billing, technical, sales, complaint) and posts them with a reply draft to the right Slack channel.

```mermaid
flowchart LR
    A[New email IMAP] --> B[Claude: category, priority, reply]
    B --> C[Pick channel]
    C --> D[Slack channel per team]
```

## Setup

1. In n8n: **Workflows → Import from File** and choose [`workflow.json`](workflow.json).
2. **Claude API key** → n8n credential *Header Auth* (Name: `x-api-key`, Value: your key from console.anthropic.com) → select it in the **Claude API** node.
3. Connect your **IMAP (your support mailbox)** credential in the matching node.
4. Open the **Config** node and fill in your settings (see table below).
5. Test it:

Send a test email to your support mailbox and activate the workflow.

## Settings (Config node)

| Setting | Meaning |
|---|---|
| `CHANNELS` | One Slack webhook URL per category |

## Why it matters

First-response time is the #1 driver of customer satisfaction. Routing and a ready reply cut it from hours to minutes.
