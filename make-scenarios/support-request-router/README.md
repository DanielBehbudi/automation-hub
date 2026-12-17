# 🎫 Support Request Router (Make)

Contact-form requests are classified by Claude (billing, technical, sales, complaint) and sent with a reply draft to the right Slack channel.

```mermaid
flowchart LR
    A[Webhook: support form] --> B[Claude: category + reply draft]
    B --> C{Router}
    C -->|billing| D[Slack #billing]
    C -->|technical| E[Slack #tech]
    C -->|sales| F[Slack #sales]
    C -->|complaint| G[Slack #management]
```

## Setup

1. In Make: **Create a new scenario → ⋯ (More) → Import Blueprint** and choose [`blueprint.json`](blueprint.json).
2. Open the **HTTP – Claude** module and replace `YOUR_CLAUDE_API_KEY` with your key from console.anthropic.com (or store it in a Make *keychain* / variable).
3. Replace the other `YOUR_…` placeholders (Slack webhook URLs, spreadsheet ID) and connect your accounts where Make asks for a connection.
4. For webhook scenarios: click the webhook module, create a webhook and copy its URL. Send one test request so Make learns the data structure.

Test it by sending a request to your webhook URL:

```bash
curl -X POST https://hook.eu1.make.com/YOUR_WEBHOOK_ID \
  -H "Content-Type: application/json" \
  -d '{"name":"Jonas","email":"jonas@example.com","subject":"Invoice wrong","message":"My last invoice shows 3 licences but we only have 2."}'
```

## How it works

- **Transform to JSON** escapes the user text safely before it goes into the API request.
- Claude answers with **structured JSON** (`output_config.format`), which **Parse JSON** turns into mappable fields.
- Only Make's built-in HTTP, JSON, router and webhook modules are used (plus Google Sheets where noted), so it runs on every Make plan.
