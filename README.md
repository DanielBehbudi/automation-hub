<p align="center">
  <img src="./assets/banner.svg" alt="Automation Hub – n8n, Zapier, Make, Claude AI agents, MCP" width="100%" />
</p>

<p align="center">
  <img src="https://img.shields.io/badge/n8n-0B1020?style=for-the-badge&logo=n8n&logoColor=EA4B71" alt="n8n" />
  <img src="https://img.shields.io/badge/Zapier-0B1020?style=for-the-badge&logo=zapier&logoColor=FF4F00" alt="Zapier" />
  <img src="https://img.shields.io/badge/Claude-0B1020?style=for-the-badge&logo=claude&logoColor=D97757" alt="Claude" />
  <img src="https://img.shields.io/badge/MCP-0B1020?style=for-the-badge&logo=modelcontextprotocol&logoColor=FFFFFF" alt="MCP" />
  <img src="https://img.shields.io/badge/Python-0B1020?style=for-the-badge&logo=python&logoColor=FFD43B" alt="Python" />
  <img src="https://img.shields.io/badge/License-MIT-0B1020?style=for-the-badge" alt="MIT License" />
</p>

<p align="center"><b>Ready-to-use automations that save companies hours every week.</b><br/>Import, plug in your keys, done.</p>

## 📦 Projects

| | Project | Stack | What it automates |
|---|---|---|---|
| 🔥 | [AI Lead Qualifier](n8n-workflows/ai-lead-qualifier) | n8n · Claude · Slack · Sheets | Scores every new lead and alerts sales about hot ones instantly |
| 📝 | [Meeting Notes → Tasks](n8n-workflows/meeting-notes-to-tasks) | n8n · Claude · Notion | Turns transcripts into a summary, decisions and assigned tasks |
| 🧾 | [Invoice Extractor](ai-agents/invoice-extractor) | Python · Claude | Reads any PDF invoice and builds one clean CSV |
| 📬 | [Inbox Triage Agent](ai-agents/inbox-triage-agent) | Python · Claude · IMAP | Sorts unread emails by priority and drafts replies |
| 🧠 | [Business CRM MCP Server](mcp-servers/business-crm-mcp) | Python · MCP | Lets Claude search contacts, manage deals and report the pipeline |
| ⚡ | [Zapier Code Steps](zapier/code-steps) | JavaScript · Zapier | Lead cleaning, order-email parsing, business-hours routing |

## 🗂️ Structure

```
automation-hub/
├── n8n-workflows/      importable n8n workflows (JSON)
├── ai-agents/          Python agents powered by Claude
├── mcp-servers/        MCP servers that connect Claude to business data
└── zapier/             copy-paste Code by Zapier steps
```

## 🚀 Getting started

Every project has its own README with setup steps. For the Python projects:

```bash
pip install -r requirements.txt
ant auth login            # or: export ANTHROPIC_API_KEY=...
```

## 💡 Need an automation for your business?

I build custom automations with n8n, Zapier, Make and AI agents, from lead handling to invoicing and support.
Get in touch on [LinkedIn](https://linkedin.com/in/danielbehbudi).

---

<sub>MIT License · © 2026 Daniel Behbudi</sub>
