# 💬 Website AI Chatbot (Make)

Backend for a website chat widget: answers visitor questions from your FAQ via Claude and responds instantly to the widget.

```mermaid
flowchart LR
    A[Webhook: chat message] --> B[Claude + your FAQ]
    B --> C[Webhook response: reply]
```

## Setup

1. In Make: **Create a new scenario → ⋯ (More) → Import Blueprint** and choose [`blueprint.json`](blueprint.json).
2. Open the **HTTP – Claude** module and replace `YOUR_CLAUDE_API_KEY` with your key from console.anthropic.com (or store it in a Make *keychain* / variable).
3. Replace the other `YOUR_…` placeholders (Slack webhook URLs, spreadsheet ID) and connect your accounts where Make asks for a connection.
4. For webhook scenarios: click the webhook module, create a webhook and copy its URL. Send one test request so Make learns the data structure.

Edit the FAQ inside the `system` text of the **Claude** HTTP module. The [`widget.html`](../../n8n-workflows/website-ai-chatbot/widget.html) from the n8n version works with this scenario too: just set its `WEBHOOK_URL` to your Make webhook.

Test it by sending a request to your webhook URL:

```bash
curl -X POST https://hook.eu1.make.com/YOUR_WEBHOOK_ID \
  -H "Content-Type: application/json" \
  -d '{"message":"Do you ship to Austria?"}'
```

## How it works

- **Transform to JSON** escapes the user text safely before it goes into the API request.
- Claude answers with **structured JSON** (`output_config.format`), which **Parse JSON** turns into mappable fields.
- Only Make's built-in HTTP, JSON, router and webhook modules are used (plus Google Sheets where noted), so it runs on every Make plan.
