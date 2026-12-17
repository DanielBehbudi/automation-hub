# 📝 Meeting Notes → Tasks (n8n + Claude + Notion)

Send a meeting transcript (from Zoom, Teams, Fireflies, tl;dv …) and get a summary, the decisions and one Notion task per action item, with the owner already filled in.

```mermaid
flowchart LR
    A[Transcript] --> B[Claude: summary, decisions, tasks]
    B --> C[Split into tasks]
    C --> D[Notion task database]
```

## Setup

1. Import `workflow.json` in n8n.
2. Environment variables:
   - `ANTHROPIC_API_KEY`
   - `NOTION_TOKEN` (internal integration token)
   - `NOTION_TASKS_DB` (database with a `Name` title and an `Owner` text property, shared with the integration)
3. Activate and send a transcript:

```bash
curl -X POST https://YOUR-N8N/webhook/meeting-transcript \
  -H "Content-Type: application/json" \
  -d '{"transcript":"Lisa: We need the new onboarding email live by Friday. Tom, can you write it? Tom: Yes. Lisa: And I will update the CRM fields."}'
```

**Result:** two tasks in Notion, “Write onboarding email” (Tom) and “Update CRM fields” (Lisa).

## Ideas to extend

- Post the summary to Slack or Teams.
- Use Asana, ClickUp or Jira instead of Notion.
- Trigger automatically when a new recording lands in Google Drive.
