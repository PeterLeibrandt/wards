import { expect, test } from "vitest";
import { ageGroup, isPaediatric } from "./age.js";
import { addDays, dateSA, fullDaysBetween, momentSA, timeSA } from "./time.js";

test("between midnight and 02:00 the date is the South African one", () => {
  expect(dateSA("2026-12-28T22:30:00Z")).toBe("2026-12-29");
  expect(timeSA("2026-12-28T22:30:00Z")).toBe("00:30");
  expect(dateSA("2026-12-28T21:59:00Z")).toBe("2026-12-28");
  expect(dateSA("2026-12-31T22:00:00Z")).toBe("2027-01-01");
  expect(dateSA(momentSA("2027-01-01", "00:00"))).toBe("2027-01-01");
});

test("days are added across months, years and leap days", () => {
  expect(addDays("2026-12-31", 1)).toBe("2027-01-01");
  expect(addDays("2027-01-01", -1)).toBe("2026-12-31");
  expect(addDays("2028-02-28", 1)).toBe("2028-02-29");
});

test("only full 24 hours count as a day", () => {
  const from = momentSA("2026-09-01", "10:00");
  expect(fullDaysBetween(from, momentSA("2026-09-02", "09:59"))).toBe(0);
  expect(fullDaysBetween(from, momentSA("2026-09-02", "10:00"))).toBe(1);
});

test("12 is paediatric, 13 is adult and unknown is neither", () => {
  expect([0, 12, 13].map(isPaediatric)).toEqual([true, true, false]);
  expect([5, 6, 12, 13].map(ageGroup)).toEqual(["Under 6", "6 to 12", "6 to 12", "Adult"]);
  expect(isPaediatric(null)).toBe(false);
  expect([null, undefined, NaN].map(ageGroup)).toEqual(["Age unknown", "Age unknown", "Age unknown"]);
});
