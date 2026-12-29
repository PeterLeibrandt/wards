import { expect, test } from "@playwright/test";

const saved = (page) => page.evaluate(() => localStorage.getItem("wards-demo"));
const message = (page) => page.getByRole("status", { name: "Demo data" });

test.beforeEach(async ({ page }) => { await page.goto("/"); });

test("shows the five fictional patients of this hospital only", async ({ page }) => {
  await expect(page.locator("tbody tr")).toHaveCount(5);
  for (const [who, ward, status] of [["A.A.", "Ward 2", "Awaiting operation"], ["B.B.", "Ward 2", "Booked for theatre"], ["C.C.", "Chilli 1", "Post-op"], ["D.D.", "Chilli 1", "Booked for theatre"], ["E.E.", "Ward 2", "Under care"]]) {
    const row = page.locator("tbody tr", { hasText: who });
    await expect(row).toContainText(ward);
    await expect(row).toContainText(status);
  }
  await expect(page.locator("body")).not.toContainText("H.H.");
  await expect(page.locator("tbody tr", { hasText: "D.D." })).toContainText("Child");
});

test("Go back changes nothing, Confirm restores the standard data and it stays after a refresh", async ({ page }) => {
  // A change left by an earlier visit: A.A. renamed in the saved copy.
  await page.getByRole("button", { name: "Reset demo data" }).click();
  await page.getByRole("button", { name: "Confirm" }).click();
  await expect(message(page)).toHaveText("The demo data was restored.");
  const standard = await saved(page);
  await page.evaluate((s) => localStorage.setItem("wards-demo", s.replace('"A.A."', '"Z.Z."')), standard);
  await page.reload();
  await expect(page.locator("tbody")).toContainText("Z.Z.");

  await page.getByRole("button", { name: "Reset demo data" }).click();
  await page.getByRole("button", { name: "Go back" }).click();
  await expect(page.locator("tbody")).toContainText("Z.Z.");
  await expect(message(page)).toHaveText("");

  await page.getByRole("button", { name: "Reset demo data" }).click();
  await page.getByRole("button", { name: "Confirm" }).click();
  await expect(page.locator("tbody")).toContainText("A.A.");
  await expect(page.locator("tbody")).not.toContainText("Z.Z.");
  await page.reload();
  await expect(page.locator("tbody")).toContainText("A.A.");
  expect(await saved(page)).toBe(standard);
});
