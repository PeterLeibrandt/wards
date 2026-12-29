import hospitals from "./hospitals.json";
import staff from "./staff.json";
import wards from "./wards.json";
import patients from "./patients.json";
import history from "./card-history.json";
import theatre from "./theatre.json";
import calls from "./calls.json";
import clinic from "./clinic.json";
import outreach from "./outreach.json";
import stock from "./stock.json";
import reports from "./reports.json";
import { addDays, dateSA, momentSA } from "../../rules/time.js";

const FILES = { ...hospitals, ...staff, ...wards, ...patients, ...history, ...theatre, ...calls, ...clinic, ...outreach, ...stock, ...reports };
const DATE = /^(?:\{today([+-]\d+)?\}|(\d{4}-\d{2}-\d{2}))(?: (\d{2}:\d{2}))?$/;

// "{today-1} 21:00" in a file becomes yesterday at 21:00, South African time.
function fill(value, today) {
  if (Array.isArray(value)) return value.map((v) => fill(v, today));
  if (value && typeof value === "object") return Object.fromEntries(Object.entries(value).map(([k, v]) => [k, fill(v, today)]));
  const m = typeof value === "string" && value.match(DATE);
  if (!m) return value;
  const date = m[2] ?? addDays(today, Number(m[1] ?? 0));
  return m[3] ? momentSA(date, m[3]) : date;
}

export const standardData = (now = Date.now()) => fill(FILES, dateSA(now));
