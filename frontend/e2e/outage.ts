import { execFileSync } from "node:child_process";
import { expect } from "@playwright/test";

/** Stops only the disposable database and waits for Fiber to report the outage. */
export async function stopOutagePostgresAndWait() {
  const containerName = process.env.OBIAD_E2E_OUTAGE_CONTAINER;
  if (!containerName) {
    throw new Error("Run database outage tests through the E2E launcher");
  }
  execFileSync("docker", ["stop", containerName], {
    timeout: 30_000,
    stdio: "pipe",
  });
  await expect
    .poll(
      async () => {
        const response = await fetch("http://127.0.0.1:8080/health", {
          signal: AbortSignal.timeout(2_000),
        });
        return response.status;
      },
      { timeout: 30_000 },
    )
    .toBe(503);
}
