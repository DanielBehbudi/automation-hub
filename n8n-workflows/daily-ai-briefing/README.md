# ☀️ Daily AI Morning Briefing

**Area:** Productivity

Every morning at 7:00: today's weather and the most important news from your favourite sources, summarised by Claude and sent to Telegram.

```mermaid
flowchart LR
    A[Daily 07:00] --> B[Weather API]
    B --> C[RSS news feeds]
    C --> D[Claude summarises]
    D --> E[Telegram message]
```

## Setup

1. In n8n: **Workflows → Import from File** and choose [`workflow.json`](workflow.json).
2. **Claude API key** → n8n credential *Header Auth* (Name: `x-api-key`, Value: your key from console.anthropic.com) → select it in the **Claude API** node.
3. Connect your **Telegram bot (create one with @BotFather)** credential in the matching node.
4. Open the **Config** node and fill in your settings (see table below).
5. Test it:

Click **Execute workflow** to get your first briefing right away.

## Settings (Config node)

| Setting | Meaning |
|---|---|
| `CITY / LAT / LON` | Your location for the weather |
| `FEEDS` | RSS feeds you want to follow |
| `TELEGRAM_CHAT_ID` | Your chat ID (send a message to @userinfobot to get it) |
| `LANGUAGE` | Language of the briefing |

## Why it matters

Instead of scrolling through ten apps, you get the essentials in one message in 60 seconds of reading.
