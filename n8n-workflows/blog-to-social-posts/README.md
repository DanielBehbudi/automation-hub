# 📣 Blog → Social Media Posts

**Area:** Marketing

Every new blog article automatically becomes a LinkedIn post, an X post and an Instagram caption, saved to your content calendar.

```mermaid
flowchart LR
    A[New RSS article] --> B[Claude writes posts]
    B --> C[Google Sheet: Content Calendar]
    B --> D[Slack: ready for review]
```

## Setup

1. In n8n: **Workflows → Import from File** and choose [`workflow.json`](workflow.json).
2. **Claude API key** → n8n credential *Header Auth* (Name: `x-api-key`, Value: your key from console.anthropic.com) → select it in the **Claude API** node.
3. Connect your **Google Sheets** credential in the matching node.
4. Open the **Config** node and fill in your settings (see table below).
5. Test it:

Set your blog's RSS URL in the **New Blog Article** trigger, then activate the workflow.

## Settings (Config node)

| Setting | Meaning |
|---|---|
| `SHEET_ID` | Google Sheet ID |
| `SHEET_NAME` | Tab, e.g. `Content Calendar` |
| `BRAND_VOICE` | How your brand sounds |
| `SLACK_WEBHOOK_URL` | Slack incoming webhook URL |

## Why it matters

Repurposing content is the cheapest way to get reach, but nobody has time to rewrite every article for three platforms.
