// The one doorway to all data. Screens import from here and nowhere else.
// Phase 5 replaces mockSource with the real backend, area by area. Screens stay the same.
import { mockSource } from "./mock/source.js";

export const { session, setup, patients, theatre, calls, clinic, outreach, stock, reports, demo } = mockSource;
