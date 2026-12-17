"""Business CRM MCP server: give Claude (Desktop, Code or any MCP client) access to your CRM.

Data lives in simple CSV files, so it works out of the box. Swap the
functions in this file for HubSpot, Pipedrive or Airtable API calls to go live.

Run:
    python server.py
"""

import csv
from datetime import date
from pathlib import Path

from mcp.server.mcpserver import MCPServer

DATA = Path(__file__).parent / "data"
CONTACTS = DATA / "contacts.csv"
DEALS = DATA / "deals.csv"

server = MCPServer(
    "business-crm",
    instructions="Tools for a small company CRM: look up contacts, track deals and log follow-ups.",
)


def _read(path: Path) -> list[dict]:
    with path.open(encoding="utf-8") as f:
        return list(csv.DictReader(f))


def _write(path: Path, rows: list[dict]) -> None:
    with path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)


@server.tool()
def search_contacts(query: str) -> list[dict]:
    """Find contacts whose name, company or email contains the query (case-insensitive)."""
    q = query.lower()
    return [c for c in _read(CONTACTS) if q in (c["name"] + c["company"] + c["email"]).lower()]


@server.tool()
def add_contact(name: str, company: str, email: str, phone: str = "") -> dict:
    """Add a new contact to the CRM and return it."""
    rows = _read(CONTACTS)
    new_id = str(max((int(r["id"]) for r in rows), default=0) + 1)
    contact = {"id": new_id, "name": name, "company": company, "email": email, "phone": phone}
    rows.append(contact)
    _write(CONTACTS, rows)
    return contact


@server.tool()
def list_deals(stage: str = "") -> list[dict]:
    """List deals, optionally filtered by stage (lead, proposal, negotiation, won, lost)."""
    deals = _read(DEALS)
    return [d for d in deals if not stage or d["stage"] == stage]


@server.tool()
def pipeline_summary() -> dict:
    """Total open pipeline value and number of deals per stage."""
    summary: dict[str, dict] = {}
    for d in _read(DEALS):
        s = summary.setdefault(d["stage"], {"deals": 0, "value_eur": 0.0})
        s["deals"] += 1
        s["value_eur"] += float(d["value_eur"])
    open_value = sum(v["value_eur"] for k, v in summary.items() if k not in ("won", "lost"))
    return {"stages": summary, "open_pipeline_eur": open_value}


@server.tool()
def update_deal(deal_id: str, stage: str, next_step: str = "") -> dict:
    """Move a deal to a new stage and set the next step. Returns the updated deal."""
    deals = _read(DEALS)
    for d in deals:
        if d["id"] == deal_id:
            d["stage"] = stage
            if next_step:
                d["next_step"] = next_step
            d["updated"] = date.today().isoformat()
            _write(DEALS, deals)
            return d
    raise ValueError(f"Deal {deal_id} not found")


if __name__ == "__main__":
    server.run()
