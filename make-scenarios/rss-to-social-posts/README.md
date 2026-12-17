# 📣 Blog RSS → Social Media Posts (Make)

Reads the newest articles from your blog's RSS feed and lets Claude write a LinkedIn post, an X post and hashtags for each, saved to Google Sheets.

```mermaid
flowchart LR
    A[Schedule: daily] --> B[Read RSS articles]
    B --> C[Claude writes posts]
    C --> D[Google Sheet: Content Calendar]
```

## Setup

1. In Make: **Create a new scenario → ⋯ (More) → Import Blueprint** and choose [`blueprint.json`](blueprint.json).
2. Open the **HTTP – Claude** module and replace `YOUR_CLAUDE_API_KEY` with your key from console.anthropic.com (or store it in a Make *keychain* / variable).
3. Replace the other `YOUR_…` placeholders (Slack webhook URLs, spreadsheet ID) and connect your accounts where Make asks for a connection.
4. For webhook scenarios: click the webhook module, create a webhook and copy its URL. Send one test request so Make learns the data structure.

**Google Sheet:** create a tab `Content Calendar` with the columns Date, Title, Link, LinkedIn, X, Hashtags.

Set the RSS URL in module 1 and schedule the scenario (e.g. daily at 08:00). Set *Date from* in the RSS module to `{{addDays(now; -1)}}` so each run only takes yesterday's articles.

## How it works

- **Transform to JSON** escapes the user text safely before it goes into the API request.
- Claude answers with **structured JSON** (`output_config.format`), which **Parse JSON** turns into mappable fields.
- Only Make's built-in HTTP, JSON, router and webhook modules are used (plus Google Sheets where noted), so it runs on every Make plan.
