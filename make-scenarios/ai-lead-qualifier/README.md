# 🔥 AI Lead Qualifier (Make)

Claude scores every new lead from your website form. Hot leads go to Slack, every lead is logged in Google Sheets.

```mermaid
flowchart LR
    A[Webhook: new lead] --> B[Claude scores lead]
    B --> C{Router}
    C -->|hot| D[Slack alert]
    C --> E[Google Sheets row]
```

## Setup

1. In Make: **Create a new scenario → ⋯ (More) → Import Blueprint** and choose [`blueprint.json`](blueprint.json).
2. Open the **HTTP – Claude** module and replace `YOUR_CLAUDE_API_KEY` with your key from console.anthropic.com (or store it in a Make *keychain* / variable).
3. Replace the other `YOUR_…` placeholders (Slack webhook URLs, spreadsheet ID) and connect your accounts where Make asks for a connection.
4. For webhook scenarios: click the webhook module, create a webhook and copy its URL. Send one test request so Make learns the data structure.

**Google Sheet:** create a tab `Leads` with the columns Date, Name, Company, Email, Score, Tier, Reason, Next step.

Test it by sending a request to your webhook URL:

```bash
curl -X POST https://hook.eu1.make.com/YOUR_WEBHOOK_ID \
  -H "Content-Type: application/json" \
  -d '{"name":"Anna Müller","company":"Müller Logistik GmbH","email":"anna@example.com","budget":"10k €","message":"We copy 200 orders a week by hand into our ERP."}'
```

## How it works

- **Transform to JSON** escapes the user text safely before it goes into the API request.
- Claude answers with **structured JSON** (`output_config.format`), which **Parse JSON** turns into mappable fields.
- Only Make's built-in HTTP, JSON, router and webhook modules are used (plus Google Sheets where noted), so it runs on every Make plan.
