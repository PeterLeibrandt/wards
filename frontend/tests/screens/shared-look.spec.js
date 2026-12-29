import { expect, test } from "@playwright/test";

let problems, outside;
test.beforeEach(async ({ page }) => {
  problems = []; outside = [];
  page.on("console", (m) => m.type() === "error" && problems.push(m.text()));
  page.on("pageerror", (e) => problems.push(e.message));
  page.on("request", (r) => !r.url().startsWith("http://127.0.0.1:4173") && outside.push(r.url()));
  await page.goto("/");
});
test.afterEach(() => {
  expect(problems).toEqual([]);
  expect(outside).toEqual([]);
});

test("the fictional-data banner is always in view", async ({ page }) => {
  const banner = page.getByRole("note");
  await expect(banner).toContainText("Fictional data only");
  await page.mouse.wheel(0, 2000);
  await expect(banner).toBeInViewport();
});

test("nothing runs off the side", async ({ page }) => {
  const extra = () => page.evaluate(() => document.documentElement.scrollWidth - document.documentElement.clientWidth);
  expect(await extra()).toBe(0);
  await page.getByRole("button", { name: "Final decision" }).click();
  expect(await extra()).toBe(0);
  const box = await page.getByRole("dialog").boundingBox();
  expect(box.x).toBeGreaterThanOrEqual(0);
  expect(box.x + box.width).toBeLessThanOrEqual(page.viewportSize().width);
});

test("the page shows no person's name", async ({ page }) => {
  const text = await page.locator("body").innerText();
  expect(text).not.toMatch(/\b(Dr|Nurse|Sister|Mr|Mrs|Ms)\b\.?\s+[A-Z]/);
  expect(text).not.toMatch(/\b[A-Z]\. ?[A-Z][a-z]+/);
});

test("form choices start empty and Other asks for text", async ({ page }) => {
  await expect(page.getByRole("button", { name: "Left" })).toHaveAttribute("aria-pressed", "false");
  await page.getByRole("button", { name: "Left" }).click();
  await expect(page.getByRole("button", { name: "Left" })).toHaveAttribute("aria-pressed", "true");
  const reason = page.getByLabel("Reason (needed)", { exact: true });
  await expect(reason).toHaveValue("");
  await expect(page.getByLabel("Specify: reason")).toHaveCount(0);
  await reason.selectOption("Other");
  await expect(page.getByText("Please type what")).toBeVisible();
  await page.getByLabel("Specify: reason").fill("Demo reason");
  await expect(page.getByText("Please type what")).toHaveCount(0);
});

for (const [button, message] of [["Important decision", "Are you sure"], ["Final decision", "will not be able to edit"]]) {
  test(`${button}: warns, and only Confirm goes ahead`, async ({ page }) => {
    const status = page.getByRole("status", { name: "Example decision" });
    await page.getByRole("button", { name: button }).click();
    await expect(page.getByRole("dialog")).toContainText(message);
    await expect(page.getByRole("button", { name: "Go back" })).toBeFocused();
    await page.getByRole("button", { name: "Go back" }).click();
    await expect(status).toHaveText("Nothing was changed.");
    await page.getByRole("button", { name: button }).click();
    await page.keyboard.press("Escape");
    await expect(page.getByRole("dialog")).toHaveCount(0);
    await expect(status).toHaveText("Nothing was changed.");
    await page.getByRole("button", { name: button }).click();
    await page.getByRole("button", { name: "Confirm" }).click();
    await expect(status).toHaveText("Confirmed.");
    await expect(page.getByRole("dialog")).toHaveCount(0);
  });
}
