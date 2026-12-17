# 🧠 Business CRM MCP Server

Give Claude direct access to your CRM through the **Model Context Protocol (MCP)**. Ask in plain language, for example *“Which deals are in negotiation and what is our open pipeline?”*, and Claude calls the right tools.

```mermaid
flowchart LR
    A[Claude Desktop / Claude Code] <-->|MCP| B[business-crm server]
    B <--> C[(Contacts & Deals)]
```

## Tools

| Tool | What it does |
|---|---|
| `search_contacts` | Find contacts by name, company or email |
| `add_contact` | Create a new contact |
| `list_deals` | List deals, optionally by stage |
| `pipeline_summary` | Open pipeline value and deals per stage |
| `update_deal` | Move a deal to a new stage and set the next step |

## Quick start

```bash
pip install -r requirements.txt
python server.py
```

**Claude Code:**

```bash
claude mcp add business-crm -- python /path/to/server.py
```

**Claude Desktop** (`claude_desktop_config.json`):

```json
{
  "mcpServers": {
    "business-crm": {
      "command": "python",
      "args": ["/path/to/business-crm-mcp/server.py"]
    }
  }
}
```

## Go live

The demo stores data in `data/*.csv`. Replace the body of each tool with calls to the HubSpot, Pipedrive, Airtable or Salesforce API; the tool names and descriptions stay the same, so Claude keeps working without changes.
