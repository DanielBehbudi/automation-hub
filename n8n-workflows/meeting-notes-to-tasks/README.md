# 📝 Meeting Notes → Notion Tasks

**Area:** Productivity

Send a meeting transcript (Zoom, Teams, Fireflies, tl;dv …) and get one Notion task per action item, with owner and due date.

```mermaid
flowchart LR
    A[Transcript] --> B[Claude: summary + tasks]
    B --> C[One item per task]
    C --> D[Notion database]
```

## Setup

1. In n8n: **Workflows → Import from File** and choose [`workflow.json`](workflow.json).
2. **Claude API key** → n8n credential *Header Auth* (Name: `x-api-key`, Value: your key from console.anthropic.com) → select it in the **Claude API** node.
3. Connect your **Notion (internal integration, shared with the database)** credential in the matching node.
4. Open the **Config** node and fill in your settings (see table below).
5. Test it:

```bash
curl -X POST https://YOUR-N8N/webhook/meeting-transcript \
  -H "Content-Type: application/json" \
  -d '{"transcript":"Lisa: The onboarding email must be live by Friday. Tom, can you write it? Tom: Sure. Lisa: I will update the CRM fields."}'
```

## Settings (Config node)

| Setting | Meaning |
|---|---|
| `NOTION_DB_ID` | ID of a Notion database with a `Name` (title) and `Owner` (text) property |

## Why it matters

Action items from meetings get lost in notes. Here every task lands where the team actually works, with an owner.
