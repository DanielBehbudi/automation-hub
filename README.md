<p align="center">
  <img src="./assets/banner.svg" alt="Automation Hub – n8n, Zapier, Make, Claude AI agents, MCP" width="100%" />
</p>

<p align="center">
  <img src="https://img.shields.io/badge/n8n-0B1020?style=for-the-badge&logo=n8n&logoColor=EA4B71" alt="n8n" />
  <img src="https://img.shields.io/badge/Make-0B1020?style=for-the-badge&logo=make&logoColor=A78BFA" alt="Make" />
  <img src="https://img.shields.io/badge/WhatsApp-0B1020?style=for-the-badge&logo=whatsapp&logoColor=25D366" alt="WhatsApp" />
  <img src="https://img.shields.io/badge/Zapier-0B1020?style=for-the-badge&logo=zapier&logoColor=FF4F00" alt="Zapier" />
  <img src="https://img.shields.io/badge/Claude-0B1020?style=for-the-badge&logo=claude&logoColor=D97757" alt="Claude" />
  <img src="https://img.shields.io/badge/MCP-0B1020?style=for-the-badge&logo=modelcontextprotocol&logoColor=FFFFFF" alt="MCP" />
  <img src="https://img.shields.io/badge/Python-0B1020?style=for-the-badge&logo=python&logoColor=FFD43B" alt="Python" />
  <img src="https://img.shields.io/badge/License-MIT-0B1020?style=for-the-badge" alt="MIT License" />
</p>

<p align="center"><b>Ready-to-use automations that save companies hours every week.</b><br/>Import, plug in your keys, done.</p>

## 🔁 n8n Workflows (19)

Import any `workflow.json` into n8n, add your credentials, edit the **Config** node, done. Every workflow is validated against the official n8n node schemas.

### 💼 Sales

| | Workflow | What it does |
|---|---|---|
| 🔥 | [AI Lead Qualifier](n8n-workflows/ai-lead-qualifier) | Claude scores every new lead in seconds. Hot leads go straight to sales on Slack, every lead is logged in Google Sheets. |
| ✉️ | [Cold Email Personalizer](n8n-workflows/cold-email-personalizer) | Turns a plain lead list into personalised cold emails: subject line, opening line and a short email for every contact. |
| 🤝 | [Stale Deal Follow-ups](n8n-workflows/crm-deal-follow-up) | Every morning it finds deals nobody touched for 7+ days and drafts a fitting follow-up email for each, delivered to Slack. |

### 📣 Marketing

| | Workflow | What it does |
|---|---|---|
| 📣 | [Blog → Social Media Posts](n8n-workflows/blog-to-social-posts) | Every new blog article automatically becomes a LinkedIn post, an X post and an Instagram caption, saved to your content calendar. |
| ⭐ | [Google Review Responder](n8n-workflows/review-responder) | New customer reviews get a thoughtful, on-brand reply draft. Negative reviews are flagged for the team. |
| 🕵️ | [Competitor Website Watch](n8n-workflows/competitor-watch) | Checks competitor pages (pricing, features, jobs) every day and tells you in plain words what changed and why it matters. |

### 🎧 Customer Support

| | Workflow | What it does |
|---|---|---|
| 🎫 | [Support Email Router](n8n-workflows/support-ticket-router) | Reads incoming support emails, classifies them (billing, technical, sales, complaint) and posts them with a reply draft to the right Slack channel. |
| 💬 | [Website AI Chatbot](n8n-workflows/website-ai-chatbot) | A chat widget for any website that answers customer questions from your own FAQ, 24/7. Includes a ready-to-embed `widget.html`. |
| 🟢 | [WhatsApp AI Customer Service Bot](n8n-workflows/whatsapp-ai-bot) | Answers customer questions on WhatsApp 24/7 from your own FAQ, remembers the conversation and hands over to a human (Slack alert) when needed. |

### 💶 Finance

| | Workflow | What it does |
|---|---|---|
| 🧾 | [Receipt Scanner (Telegram)](n8n-workflows/receipt-scanner-telegram) | Snap a photo of a receipt in Telegram; Claude reads merchant, date, amount, VAT and category and logs it to Google Sheets. |
| 💶 | [Overdue Invoice Reminders](n8n-workflows/invoice-payment-reminders) | Every weekday it checks your invoice list and sends a polite reminder for overdue invoices, firmer the longer they are late. |

### 🧑‍💼 HR & Recruiting

| | Workflow | What it does |
|---|---|---|
| 🧑‍💼 | [AI CV Screener](n8n-workflows/cv-screener) | Candidates upload their CV through a form. Claude rates it against the job profile, logs it to Google Sheets and alerts you about strong matches. |
| 👋 | [New Employee Onboarding](n8n-workflows/employee-onboarding) | HR fills in one form. The new hire gets a personal welcome email with a first-week plan, and the team gets a Slack announcement. |

### ⚡ Productivity

| | Workflow | What it does |
|---|---|---|
| 📝 | [Meeting Notes → Notion Tasks](n8n-workflows/meeting-notes-to-tasks) | Send a meeting transcript (Zoom, Teams, Fireflies, tl;dv …) and get one Notion task per action item, with owner and due date. |
| 🤖 | [Personal AI Assistant (Telegram)](n8n-workflows/telegram-ai-assistant) | Your own Claude assistant in Telegram that remembers the conversation. Send `/reset` to start fresh. |
| ☀️ | [Daily AI Morning Briefing](n8n-workflows/daily-ai-briefing) | Every morning at 7:00: today's weather and the most important news from your favourite sources, summarised by Claude and sent to Telegram. |

### 🛠️ IT & Operations

| | Workflow | What it does |
|---|---|---|
| 🚦 | [Website Uptime Monitor](n8n-workflows/website-uptime-monitor) | Checks your websites every 5 minutes and alerts Slack when one goes down, and again when it is back up. No AI, no cost. |

### 🛒 E-Commerce

| | Workflow | What it does |
|---|---|---|
| 🛍️ | [SEO Product Description Generator](n8n-workflows/product-description-generator) | Turns a list of products with a few keywords into SEO titles, product descriptions, bullet points and meta descriptions. |
| 📦 | [Order → Invoice Email](n8n-workflows/order-to-invoice) | Receives new orders by webhook (Shopify, WooCommerce, any shop), logs them in Google Sheets and sends the customer a clean order confirmation with invoice details. |

## 🟣 Make Scenarios (5)

Import any `blueprint.json` in Make via **Import Blueprint**, replace the `YOUR_…` placeholders, done.

| | Scenario | What it does |
|---|---|---|
| 🔥 | [AI Lead Qualifier](make-scenarios/ai-lead-qualifier) | Claude scores every new lead from your website form. Hot leads go to Slack, every lead is logged in Google Sheets. |
| 💬 | [Website AI Chatbot](make-scenarios/website-chatbot) | Backend for a website chat widget: answers visitor questions from your FAQ via Claude and responds instantly to the widget. |
| 🎫 | [Support Request Router](make-scenarios/support-request-router) | Contact-form requests are classified by Claude (billing, technical, sales, complaint) and sent with a reply draft to the right Slack channel. |
| 📣 | [Blog RSS → Social Media Posts](make-scenarios/rss-to-social-posts) | Reads the newest articles from your blog's RSS feed and lets Claude write a LinkedIn post, an X post and hashtags for each, saved to Google Sheets. |
| ⭐ | [Review Reply Assistant](make-scenarios/review-responder) | New customer reviews (Google, Trustpilot, any platform via webhook) get an on-brand reply draft in Slack; negative ones are flagged. |

## 🤖 AI Agents, MCP & Zapier

| | Project | Stack | What it does |
|---|---|---|---|
| 🧾 | [Invoice Extractor](ai-agents/invoice-extractor) | Python · Claude | Reads any PDF invoice and builds one clean CSV |
| 📬 | [Inbox Triage Agent](ai-agents/inbox-triage-agent) | Python · Claude · IMAP | Sorts unread emails by priority and drafts replies |
| 🧠 | [Business CRM MCP Server](mcp-servers/business-crm-mcp) | Python · MCP | Lets Claude search contacts, manage deals and report the pipeline |
| ⚡ | [Zapier Code Steps](zapier/code-steps) | JavaScript · Zapier | Lead cleaning, order-email parsing, business-hours routing |

## 🗂️ Structure

```
automation-hub/
├── n8n-workflows/      19 importable n8n workflows (JSON + guide)
├── make-scenarios/     5 Make blueprints (JSON + guide)
├── ai-agents/          Python agents powered by Claude
├── mcp-servers/        MCP servers that connect Claude to business data
└── zapier/             copy-paste Code by Zapier steps
```

## 🚀 Getting started

Every project has its own README with setup steps.

**n8n workflows:** create a *Header Auth* credential once (Name `x-api-key`, Value: your Claude API key) and select it in each **Claude API** node.

**Python projects:**

```bash
pip install -r requirements.txt
ant auth login            # or: export ANTHROPIC_API_KEY=...
```

## 💡 Need an automation for your business?

I build custom automations with n8n, Zapier, Make and AI agents, from lead handling to invoicing and support.
Get in touch on [LinkedIn](https://linkedin.com/in/danielbehbudi).

---

<sub>MIT License · © 2026 Daniel Behbudi</sub>
