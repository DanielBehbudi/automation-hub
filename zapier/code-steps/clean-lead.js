// Code by Zapier: clean and normalise lead data before it reaches your CRM.
// Input fields: name, email, phone, company

const titleCase = (s) =>
  (s || '')
    .trim()
    .toLowerCase()
    .replace(/\s+/g, ' ')
    .replace(/(^|[\s\-'])(\p{L})/gu, (m, sep, ch) => sep + ch.toUpperCase());

const email = (inputData.email || '').trim().toLowerCase();
const validEmail = /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(email);

// Phone to E.164, defaulting to Germany (+49)
let phone = (inputData.phone || '').replace(/[^\d+]/g, '');
if (phone.startsWith('00')) phone = '+' + phone.slice(2);
else if (phone.startsWith('0')) phone = '+49' + phone.slice(1);
else if (phone && !phone.startsWith('+')) phone = '+' + phone;

const fullName = titleCase(inputData.name);
const parts = fullName.split(' ');

output = {
  full_name: fullName,
  first_name: parts[0] || '',
  last_name: parts.slice(1).join(' '),
  email,
  valid_email: validEmail,
  phone,
  company: (inputData.company || '').trim(),
};
