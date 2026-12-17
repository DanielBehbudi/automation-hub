# 📬 Inbox Triage Agent (Python + Claude)

Start your day with a sorted inbox: every unread email is classified, prioritised and summarised, and Claude writes a reply draft wherever one is needed.

```mermaid
flowchart LR
    A[Unread emails via IMAP] --> B[Claude: category, priority, summary]
    B --> C[Reply drafts]
    C --> D[triage.md sorted by priority]
```

## Quick start

```bash
pip install -r requirements.txt
ant auth login            # or: export ANTHROPIC_API_KEY=...
export IMAP_HOST=imap.gmail.com
export IMAP_USER=you@example.com
export IMAP_PASSWORD=your-app-password
python triage.py --limit 20
```

```
🔴 customer   Order #4812 arrived damaged
🟠 sales_lead Request for a quote: CRM automation
⚪ newsletter Weekly marketing digest
Saved triage.md
```

## Safe by design

- The mailbox is opened **read-only**: nothing is sent, deleted or marked as read.
- Drafts use placeholders like `[DATE]` instead of inventing facts.

## Extend it

- Run it every morning via cron, n8n or Make.
- Push urgent emails to Slack or Microsoft Teams.
- Save the drafts directly into your Gmail drafts folder.
