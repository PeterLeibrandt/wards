import { expect, test } from "vitest";
import { isOther, otherTextMissing } from "./other.js";
import { WARNINGS } from "./warnings.js";

test("Other is recognised however it is written", () => {
  expect(isOther("Other")).toBe(true);
  expect(isOther("other bone")).toBe(true);
  expect(isOther("Mother")).toBe(false);
  expect(isOther("Otherwise well")).toBe(false);
  expect(isOther("")).toBe(false);
  expect(isOther(undefined)).toBe(false);
});

test("Other needs real text, and spaces do not count", () => {
  expect(otherTextMissing("Other", "")).toBe(true);
  expect(otherTextMissing("Other", "   ")).toBe(true);
  expect(otherTextMissing("Other", "Demo reason")).toBe(false);
  expect(otherTextMissing("Awaiting implant", "")).toBe(false);
});

test("a final warning says it cannot be edited", () => {
  expect(WARNINGS.final.message).toMatch(/final.*not be able to edit/i);
  expect(WARNINGS.important.message).toMatch(/are you sure/i);
});
