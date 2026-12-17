# 🤖 Personal AI Assistant (Telegram)

**Area:** Productivity

Your own Claude assistant in Telegram that remembers the conversation. Send `/reset` to start fresh.

```mermaid
flowchart LR
    A[Telegram message] --> B[Load chat memory]
    B --> C[Claude replies]
    C --> D[Save memory]
    D --> E[Telegram reply]
```

## Setup

1. In n8n: **Workflows → Import from File** and choose [`workflow.json`](workflow.json).
2. **Claude API key** → n8n credential *Header Auth* (Name: `x-api-key`, Value: your key from console.anthropic.com) → select it in the **Claude API** node.
3. Connect your **Telegram bot (create one with @BotFather)** credential in the matching node.
4. Open the **Config** node and fill in your settings (see table below).
5. Test it:

Activate the workflow and write to your bot. The memory works in active (production) mode.

## Settings (Config node)

| Setting | Meaning |
|---|---|
| `SYSTEM_PROMPT` | Personality and rules of your assistant |
| `MAX_HISTORY` | How many messages it remembers per chat |

## Why it matters

An assistant in the messenger you already use: drafting messages, translating, brainstorming, explaining, on the go.
