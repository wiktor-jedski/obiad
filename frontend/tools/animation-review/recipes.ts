import { readdirSync, readFileSync } from "node:fs";
import { join, resolve } from "node:path";
import { gasMarkReferences } from "./rules";

function checkRecipe(path: string) {
  const { id, steps } = JSON.parse(readFileSync(path, "utf8"));
  if (
    !Number.isSafeInteger(id) ||
    id < 1 ||
    !Array.isArray(steps) ||
    !steps.length
  ) {
    throw new Error("Expected a recipe ID and a nonempty steps array");
  }
  let affected = 0;
  for (const [index, instruction] of steps.entries()) {
    let evidence = "";
    for (const reference of gasMarkReferences(instruction)) {
      evidence += evidence ? `, ${reference}` : reference;
    }
    if (evidence) {
      console.log(`GAS-1 ${id}/${index + 1}: ${evidence}`);
      affected++;
    }
  }
  return { steps: steps.length, affected };
}

function scan(directory: string) {
  const files = readdirSync(directory).filter((name) => name.endsWith(".json"));
  if (!files.length) throw new Error(`No recipe JSON files in ${directory}`);
  files.sort(new Intl.Collator("en", { numeric: true }).compare);
  let steps = 0;
  let affected = 0;
  let affectedRecipes = 0;
  let incomplete = 0;
  for (const file of files) {
    try {
      const recipe = checkRecipe(join(directory, file));
      steps += recipe.steps;
      affected += recipe.affected;
      if (recipe.affected) affectedRecipes++;
    } catch (error) {
      console.error(`${file}: ${error}`);
      incomplete++;
    }
  }
  console.log(
    `Checked ${files.length - incomplete}/${files.length} recipes, ${steps} steps; GAS-1 in ${affected} steps across ${affectedRecipes} recipes.`,
  );
  return incomplete ? 2 : affected ? 1 : 0;
}

try {
  const args = process.argv.slice(2);
  if (args.length > 1)
    throw new Error("Usage: bun run review:recipes [meal-directory]");
  process.exitCode = scan(
    args[0] ?? resolve(import.meta.dir, "../../../data/meals"),
  );
} catch (error) {
  console.error(error instanceof Error ? error.message : String(error));
  process.exitCode = 2;
}
