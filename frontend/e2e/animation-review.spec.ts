import { expect, test } from "@playwright/test";
import { spawnSync } from "node:child_process";

function review(origin: string, selection: string) {
  return spawnSync(
    "bun",
    ["run", "review:animations", "--origin", origin, selection],
    { encoding: "utf8", timeout: 25_000 },
  );
}

test("review reports gas references, minute primes and changing targets by recipe step", ({
  baseURL,
}) => {
  const result = review(baseURL!, "3");
  expect(result.status, result.stderr).toBe(1);
  expect(result.stdout).toMatch(/GAS-1 3\/1: .*gas mark 4/i);
  expect(result.stdout).toMatch(/GAS-1 3\/2: .*gas mark 4/i);
  expect(result.stdout).toMatch(/TIMER-2 3\/2: .*5′/);
  expect(result.stdout).toMatch(/TIMER-2 3\/2: .*10'/);
  expect(result.stdout).toMatch(/TIMER-4 3\/2: .*0:00 h.*1:29 h/);
  expect(result.stdout).toMatch(/TIMER-4 3\/2: .*78°C.*188°C/);
  expect(result.stdout).not.toContain(" 3/3:");
});

test("a moving clock hand, hidden labels and a cook's timer on a gas hob pass", ({
  baseURL,
}) => {
  const result = review(baseURL!, "3/3");
  expect(result.status, result.stderr).toBe(0);
  expect(result.stdout).toContain("Checked 1 step(s); 0 finding(s).");
});

test("an unchecked recipe step is not a pass", ({ baseURL }) => {
  const result = review(baseURL!, "3/4");
  expect(result.status).toBe(2);
  expect(result.stderr).toContain("3/4: recipe has only 3 steps");
});
