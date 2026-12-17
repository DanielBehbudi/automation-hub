// Code by Zapier: route requests depending on business hours.
// Input field: timezone (optional, default Europe/Berlin)
// Mon-Fri 09:00-18:00 → route "live" (e.g. Slack ping), otherwise "ticket".

const tz = inputData.timezone || 'Europe/Berlin';
const OPEN = 9;
const CLOSE = 18;

const now = new Date();
const local = new Date(now.toLocaleString('en-US', { timeZone: tz }));
const day = local.getDay(); // 0 = Sunday
const hour = local.getHours() + local.getMinutes() / 60;

const isWeekday = day >= 1 && day <= 5;
const isOpen = isWeekday && hour >= OPEN && hour < CLOSE;

// Next opening time
const next = new Date(local);
if (isOpen) {
  // already open
} else {
  if (isWeekday && hour < OPEN) {
    // later today
  } else {
    next.setDate(next.getDate() + 1);
  }
  while (next.getDay() === 0 || next.getDay() === 6) next.setDate(next.getDate() + 1);
  next.setHours(OPEN, 0, 0, 0);
}

output = {
  is_open: isOpen,
  route: isOpen ? 'live' : 'ticket',
  next_open: isOpen ? 'now' : next.toLocaleString('de-DE', { weekday: 'long', hour: '2-digit', minute: '2-digit' }),
  timezone: tz,
};
