// Code by Zapier: pull order data out of a plain-text order confirmation email.
// Input field: body
// Expects lines like "2 x Desk Lamp - 39,90 €" and "Order #4812" / "Total: 119,70 €".

const body = inputData.body || '';
const toNumber = (s) => parseFloat(s.replace(/\./g, '').replace(',', '.'));

const orderMatch = body.match(/order\s*(?:no\.?|number|#)\s*:?\s*([A-Z0-9-]+)/i);
const totalMatch = body.match(/total\s*:?\s*([\d.,]+)\s*(?:€|eur)/i);

const items = [];
const itemRe = /^\s*(\d+)\s*x\s+(.+?)\s+[-–]\s+([\d.,]+)\s*(?:€|eur)/gim;
let m;
while ((m = itemRe.exec(body)) !== null) {
  items.push({ quantity: parseInt(m[1], 10), product: m[2].trim(), price: toNumber(m[3]) });
}

output = {
  order_number: orderMatch ? orderMatch[1] : '',
  item_count: items.length,
  items_json: JSON.stringify(items),
  products: items.map((i) => `${i.quantity}x ${i.product}`).join(', '),
  total: totalMatch ? toNumber(totalMatch[1]) : items.reduce((s, i) => s + i.quantity * i.price, 0),
};
