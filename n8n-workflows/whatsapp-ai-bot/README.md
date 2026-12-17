# 🟢 WhatsApp AI Customer Service Bot

**Area:** Customer Support

Answers customer questions on WhatsApp 24/7 from your own FAQ, remembers the conversation and hands over to a human (Slack alert) when needed.

```mermaid
flowchart LR
    A[WhatsApp message] --> B[Load chat memory]
    B --> C[Claude + your FAQ]
    C --> D[WhatsApp reply]
    C --> E{Needs a human?}
    E -->|yes| F[Slack alert]
```

## Setup

1. In n8n: **Workflows → Import from File** and choose [`workflow.json`](workflow.json).
2. **Claude API key** → n8n credential *Header Auth* (Name: `x-api-key`, Value: your key from console.anthropic.com) → select it in the **Claude API** node.
3. Connect your **WhatsApp Business Cloud (Meta app: access token + phone number ID; the trigger needs the app ID and secret)** credential in the matching node.
4. Open the **Config** node and fill in your settings (see table below).
5. Test it:

Activate the workflow, register the production webhook URL of the **WhatsApp Message** trigger in your Meta app (it does this automatically with the WhatsApp OAuth credential) and send a message to your business number.

## Settings (Config node)

| Setting | Meaning |
|---|---|
| `COMPANY` | Company name |
| `KNOWLEDGE` | FAQ, prices, opening hours … as plain text |
| `MAX_HISTORY` | How many messages it remembers per customer |
| `SLACK_WEBHOOK_URL` | Slack incoming webhook URL |

## Good to know

- Replies are free-form text, which WhatsApp allows within 24 hours of the customer's last message.
- The memory lives in the workflow's static data and works in active (production) mode.
- Customers can type *human*, *Mitarbeiter* or similar at any time; Claude then sets `handoff` and your team is alerted.

## Why it matters

WhatsApp is where customers already are. Instant answers at night and on weekends win deals, and the human handover keeps it personal.
