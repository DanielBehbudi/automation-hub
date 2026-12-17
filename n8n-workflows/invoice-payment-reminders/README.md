# 💶 Overdue Invoice Reminders

**Area:** Finance

Every weekday it checks your invoice list and sends a polite reminder for overdue invoices, firmer the longer they are late.

```mermaid
flowchart LR
    A[Weekdays 09:00] --> B[Google Sheet: Invoices]
    B --> C[Find overdue]
    C --> D[Claude writes reminder]
    D --> E[Send email]
```

## Setup

1. In n8n: **Workflows → Import from File** and choose [`workflow.json`](workflow.json).
2. **Claude API key** → n8n credential *Header Auth* (Name: `x-api-key`, Value: your key from console.anthropic.com) → select it in the **Claude API** node.
3. Connect your **Google Sheets** credential in the matching node.
4. Connect your **SMTP (your email account)** credential in the matching node.
5. Open the **Config** node and fill in your settings (see table below).
6. Test it:

Leave `TEST_EMAIL` set to your own address, add an overdue invoice and click **Execute workflow**. Clear `TEST_EMAIL` when you are happy with the emails.

## Settings (Config node)

| Setting | Meaning |
|---|---|
| `SHEET_ID` | Google Sheet ID |
| `SHEET_NAME` | Tab with invoices (columns: invoice_number, customer, email, amount, due_date (YYYY-MM-DD), status) |
| `FROM_EMAIL` | Sender address |
| `COMPANY` | Your company name |
| `TEST_EMAIL` | While set, all reminders go to this address instead of customers |

## Why it matters

Late payments hurt cash flow, and chasing them is awkward. Friendly, consistent reminders get paid faster.
