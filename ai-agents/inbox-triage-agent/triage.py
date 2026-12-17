"""Inbox Triage Agent: sort unread emails and draft replies with Claude.

Reads unread emails over IMAP (read-only, nothing is sent or changed),
classifies each one and writes a Markdown report with suggested replies.

Usage:
    export IMAP_HOST=imap.gmail.com IMAP_USER=you@example.com IMAP_PASSWORD=app-password
    python triage.py --limit 20 --out triage.md
"""

import argparse
import email
import imaplib
import os
from email.header import decode_header, make_header
from typing import Literal

import anthropic
from pydantic import BaseModel

MODEL = "claude-opus-5-5"

SYSTEM = (
    "You are an executive assistant. Classify each email and, if it needs an answer, "
    "write a short, friendly reply draft in the language of the email. "
    "Never invent facts, prices or dates: use placeholders like [DATE] instead."
)


class Triage(BaseModel):
    category: Literal["customer", "sales_lead", "invoice", "support", "internal", "newsletter", "spam"]
    priority: Literal["urgent", "today", "this_week", "ignore"]
    summary: str
    needs_reply: bool
    reply_draft: str  # empty if no reply is needed


def fetch_unread(limit: int) -> list[dict]:
    imap = imaplib.IMAP4_SSL(os.environ["IMAP_HOST"])
    imap.login(os.environ["IMAP_USER"], os.environ["IMAP_PASSWORD"])
    imap.select("INBOX", readonly=True)
    _, data = imap.search(None, "UNSEEN")
    ids = data[0].split()[-limit:]
    mails = []
    for msg_id in reversed(ids):
        _, msg_data = imap.fetch(msg_id, "(BODY.PEEK[])")
        msg = email.message_from_bytes(msg_data[0][1])
        body = ""
        for part in msg.walk():
            if part.get_content_type() == "text/plain" and not part.get_filename():
                body = part.get_payload(decode=True).decode(part.get_content_charset() or "utf-8", "replace")
                break
        mails.append({
            "from": str(make_header(decode_header(msg.get("From", "")))),
            "subject": str(make_header(decode_header(msg.get("Subject", "")))),
            "body": body[:8000],
        })
    imap.logout()
    return mails


def triage(client: anthropic.Anthropic, mail: dict) -> Triage | None:
    response = client.beta.messages.parse(
        model=MODEL,
        max_tokens=4000,
        betas=["server-side-fallback-2026-07-01"],
        fallbacks="default",
        output_config={"effort": "low"},
        output_format=Triage,
        system=SYSTEM,
        messages=[{
            "role": "user",
            "content": f"From: {mail['from']}\nSubject: {mail['subject']}\n\n{mail['body']}",
        }],
    )
    if response.stop_reason == "refusal":
        return None
    return response.parsed_output


PRIO_ORDER = {"urgent": 0, "today": 1, "this_week": 2, "ignore": 3}
PRIO_ICON = {"urgent": "🔴", "today": "🟠", "this_week": "🟡", "ignore": "⚪"}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--limit", type=int, default=20)
    parser.add_argument("--out", default="triage.md")
    args = parser.parse_args()

    client = anthropic.Anthropic()
    results = []
    for mail in fetch_unread(args.limit):
        t = triage(client, mail)
        if t:
            results.append((mail, t))
            print(f"{PRIO_ICON[t.priority]} {t.category:<10} {mail['subject'][:60]}")

    results.sort(key=lambda r: PRIO_ORDER[r[1].priority])
    lines = ["# Inbox Triage\n"]
    for mail, t in results:
        lines.append(f"## {PRIO_ICON[t.priority]} {mail['subject']}")
        lines.append(f"**From:** {mail['from']} · **Category:** {t.category} · **Priority:** {t.priority}\n")
        lines.append(f"{t.summary}\n")
        if t.needs_reply and t.reply_draft:
            lines.append("**Suggested reply:**\n")
            lines.append("> " + t.reply_draft.replace("\n", "\n> ") + "\n")
    with open(args.out, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    print(f"\nSaved {args.out}")


if __name__ == "__main__":
    main()
