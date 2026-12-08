import { expect, test } from "bun:test";
import { mkdtempSync, rmSync, writeFileSync } from "node:fs";
import { tmpdir } from "node:os";
import { join } from "node:path";

test("review all written steps without animation assets or a browser", () => {
  const dir = mkdtempSync(join(tmpdir(), "gas-mark-recipes-"));
  const scan = () =>
    Bun.spawnSync([process.execPath, join(import.meta.dir, "recipes.ts"), dir]);
  try {
    expect(scan().exitCode).toBe(2);
    writeFileSync(
      join(dir, "one.json"),
      JSON.stringify({
        id: 1,
        steps: ["Use a gas hob.", "Bake at 180°C (160°C fan)."],
      }),
    );
    expect(scan().exitCode).toBe(0);
    writeFileSync(
      join(dir, "two.json"),
      JSON.stringify({ id: 2, steps: ["Mix.", "Bake at Gas Mark 4."] }),
    );
    writeFileSync(
      join(dir, "three.json"),
      JSON.stringify({ id: 3, steps: ["Preheat to gas ½."] }),
    );
    const result = scan();
    expect(result.exitCode).toBe(1);
    expect(result.stdout.toString()).toContain("GAS-1 2/2: Gas Mark 4");
    expect(result.stdout.toString()).toContain("GAS-1 3/1: gas ½");
    expect(result.stdout.toString()).toContain(
      "3/3 recipes, 5 steps; GAS-1 in 2 steps across 2 recipes",
    );
    writeFileSync(join(dir, "bad.json"), "{}");
    const incomplete = scan();
    expect(incomplete.exitCode).toBe(2);
    expect(incomplete.stderr.toString()).toContain("bad.json");
    expect(incomplete.stdout.toString()).toContain("GAS-1 2/2: Gas Mark 4");
  } finally {
    rmSync(dir, { recursive: true, force: true });
  }
});
