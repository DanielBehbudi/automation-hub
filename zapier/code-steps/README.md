# ⚡ Zapier Code Steps

Copy-paste JavaScript for **Code by Zapier → Run JavaScript**. Each snippet solves a problem that normally needs several Zap steps or a paid add-on.

| File | Input fields (`inputData`) | Output |
|---|---|---|
| [`clean-lead.js`](clean-lead.js) | `name`, `email`, `phone`, `company` | Normalised name, lower-case email, E.164 phone (DE default), first/last name, `valid_email` flag |
| [`parse-order-email.js`](parse-order-email.js) | `body` | Order number, items with quantity and price, total amount |
| [`business-hours-router.js`](business-hours-router.js) | `timezone` (optional) | `is_open`, `next_open` and `route` (`live` or `ticket`) |

## How to use

1. Add a **Code by Zapier** step and choose **Run JavaScript**.
2. Map the input fields listed above.
3. Paste the file content. The returned `output` object is available in all later steps.
