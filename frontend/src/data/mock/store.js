import { standardData } from "./seed.js";

// Raise this number when the shape of the fake data changes. Old copies are then replaced.
const VERSION = 1;
const KEY = "wards-demo";
let memory = null;

function read() {
  if (memory) return memory;
  try {
    const saved = JSON.parse(localStorage.getItem(KEY));
    if (saved?.version === VERSION && saved.tables) memory = saved.tables;
  } catch { /* No saved copy, or the browser blocks storage. */ }
  return memory ?? (memory = standardData());
}

// Tell the caller when nothing was kept, instead of losing the change silently.
function save(tables) {
  try {
    localStorage.setItem(KEY, JSON.stringify({ version: VERSION, tables }));
  } catch {
    throw new Error("This browser could not save the change. Its storage is full or blocked.");
  }
  memory = tables;
}

// Another tab changed the data: read it again next time.
if (typeof window !== "undefined") window.addEventListener("storage", (e) => { if (e.key === KEY || e.key === null) memory = null; });

// Copies go out, so a screen can never change the data by accident.
export const table = (name) => {
  const rows = read()[name];
  if (!rows) throw new Error(`Unknown table: ${name}`);
  return structuredClone(rows);
};

// All or nothing: if "work" throws, nothing is saved.
export function change(work) {
  const copy = structuredClone(read());
  const result = work(copy);
  save(copy);
  return structuredClone(result);
}

export const reset = () => save(standardData());
