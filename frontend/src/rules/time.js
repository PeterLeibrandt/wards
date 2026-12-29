// All dates and times are South African (UTC+2, no summer time), whatever the device is set to.
const OFFSET = "+02:00";
const parts = new Intl.DateTimeFormat("en-CA", { timeZone: "Africa/Johannesburg", year: "numeric", month: "2-digit", day: "2-digit", hour: "2-digit", minute: "2-digit", hourCycle: "h23" });

function split(moment) {
  const p = Object.fromEntries(parts.formatToParts(new Date(moment)).map((x) => [x.type, x.value]));
  return { date: `${p.year}-${p.month}-${p.day}`, time: `${p.hour}:${p.minute}` };
}
export const dateSA = (moment = Date.now()) => split(moment).date;
export const timeSA = (moment = Date.now()) => split(moment).time;
export const momentSA = (date, time) => `${date}T${time}:00${OFFSET}`;

export function addDays(date, days) {
  const d = new Date(`${date}T00:00:00Z`);
  d.setUTCDate(d.getUTCDate() + days);
  return d.toISOString().slice(0, 10);
}

// Every full 24 hours is one day. A stay under 24 hours is 0 days.
export const hoursBetween = (from, to) => (new Date(to) - new Date(from)) / 3_600_000;
export const fullDaysBetween = (from, to) => Math.floor(hoursBetween(from, to) / 24);
