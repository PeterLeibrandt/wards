import { defineConfig } from "@playwright/test";

// On your own computer the tests use the installed Edge. GitHub installs Chromium.
const browser = process.env.CI ? {} : { channel: "msedge" };

export default defineConfig({
  testDir: "tests/screens",
  fullyParallel: true,
  workers: process.env.CI ? 2 : 3,
  forbidOnly: !!process.env.CI,
  timeout: 20_000,
  use: { baseURL: "http://127.0.0.1:4173", timezoneId: "Africa/Johannesburg", locale: "en-ZA", ...browser },
  projects: [
    { name: "computer", use: { viewport: { width: 1280, height: 800 } } },
    { name: "phone", use: { viewport: { width: 360, height: 740 }, hasTouch: true, isMobile: true } },
  ],
  webServer: { command: "node node_modules/vite/bin/vite.js build && node node_modules/vite/bin/vite.js preview --host 127.0.0.1 --port 4173 --strictPort", url: "http://127.0.0.1:4173", reuseExistingServer: false, timeout: 60_000 },
});
