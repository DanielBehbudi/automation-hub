# 💬 Website AI Chatbot

**Area:** Customer Support

A chat widget for any website that answers customer questions from your own FAQ, 24/7. Includes a ready-to-embed `widget.html`.

```mermaid
flowchart LR
    A[Website widget] -->|POST /chat| B[Claude + your FAQ]
    B --> C[Answer back to widget]
```

## Setup

1. In n8n: **Workflows → Import from File** and choose [`workflow.json`](workflow.json).
2. **Claude API key** → n8n credential *Header Auth* (Name: `x-api-key`, Value: your key from console.anthropic.com) → select it in the **Claude API** node.
3. Open the **Config** node and fill in your settings (see table below).
4. Test it:

```bash
curl -X POST https://YOUR-N8N/webhook/chat \
  -H "Content-Type: application/json" \
  -d '{"message":"What are your opening hours?","history":[]}'
```

## Settings (Config node)

| Setting | Meaning |
|---|---|
| `COMPANY` | Company name |
| `KNOWLEDGE` | Your FAQ, prices, opening hours … as plain text |
| `CONTACT` | Where to send people when the bot can't help |

## Add it to your website

1. Open `widget.html` and set `WEBHOOK_URL` to your production webhook URL.
2. Paste the `<style>`, the widget `<div>` and the `<script>` into your site (or host the file and load it in an iframe).

## Why it matters

Most website questions are the same 20 questions. The bot answers them instantly and hands over to a human when it doesn't know.
