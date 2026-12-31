import path from "node:path";
import { defineConfig, devices } from "@playwright/test";

const port = Number(process.env.PLAYWRIGHT_PORT || "5199");
const baseURL = `http://127.0.0.1:${port}`;
const outDir = process.env.QA_LOOP_OUT_DIR || path.join("artifacts", "qa-loop", "latest");

export default defineConfig({
  testDir: "e2e",
  fullyParallel: false,
  forbidOnly: !!process.env.CI,
  retries: 0,
  workers: 1,
  outputDir: path.join(outDir, "playwright-artifacts"),
  reporter: [
    ["list"],
    ["json", { outputFile: path.join(outDir, "playwright_results.json") }]
  ],
  timeout: 75_000,
  use: {
    baseURL,
    headless: true,
    video: "on",
    screenshot: "on",
    trace: "retain-on-failure"
  },
  projects: [
    {
      name: "chromium",
      use: { ...devices["Desktop Chrome"] }
    }
  ],
  webServer: {
    command: `npm run preview -- --host 127.0.0.1 --port ${port} --strictPort`,
    url: baseURL,
    reuseExistingServer: false,
    timeout: 120_000
  }
});
