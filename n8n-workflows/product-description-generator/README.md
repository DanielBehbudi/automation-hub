# 🛍️ SEO Product Description Generator

**Area:** E-Commerce

Turns a list of products with a few keywords into SEO titles, product descriptions, bullet points and meta descriptions.

```mermaid
flowchart LR
    A[Google Sheet: Products] --> B[Claude writes SEO copy]
    B --> C[Google Sheet: Descriptions]
```

## Setup

1. In n8n: **Workflows → Import from File** and choose [`workflow.json`](workflow.json).
2. **Claude API key** → n8n credential *Header Auth* (Name: `x-api-key`, Value: your key from console.anthropic.com) → select it in the **Claude API** node.
3. Connect your **Google Sheets** credential in the matching node.
4. Open the **Config** node and fill in your settings (see table below).
5. Test it:

Add a few products to the `Products` tab and click **Execute workflow**.

## Settings (Config node)

| Setting | Meaning |
|---|---|
| `SHEET_ID` | Google Sheet ID |
| `INPUT_SHEET` | Tab with products (columns: sku, name, features, audience, price) |
| `OUTPUT_SHEET` | Tab for the results |
| `SHOP_STYLE` | Tone of your shop |
| `LANGUAGE` | Output language |

## Why it matters

Good product copy sells and ranks, but writing it for hundreds of products takes weeks. Import the result into Shopify, WooCommerce or Shopware.
