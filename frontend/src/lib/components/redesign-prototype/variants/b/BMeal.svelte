<script lang="ts">
  import { formatMacronutrientValue, getDictionary } from "../../../../i18n";
  import { interfaceLanguage } from "../../../../interfaceLanguage";
  import {
    formatNutritionError,
    nutritionFieldLabel,
    type NutritionEditError,
  } from "../../../../nutritionEditing";
  import { recipeSiteName } from "../../../../recipeSources";
  import RecipeStepGuide from "../../../RecipeStepGuide.svelte";
  import { createMealState, type MealState } from "../../mealState.svelte";
  import PrototypeImage from "../../PrototypeImage.svelte";
  import PrototypeNumberInput from "../../PrototypeNumberInput.svelte";
  import BVariantShell from "./BVariantShell.svelte";

  let { id }: { id: number } = $props();
  const dictionary = $derived(getDictionary($interfaceLanguage));
  let meal = $state.raw<MealState>();
  let error = $state<NutritionEditError>();
  let attempt = $state(0);
  $effect(() => {
    void attempt;
    meal = createMealState(id);
    error = undefined;
  });
  const recipe = $derived(meal?.recipe);
  const source = $derived(recipe ? URL.parse(recipe.source) : null);
  const number = $derived(
    new Intl.NumberFormat($interfaceLanguage, { maximumSignificantDigits: 6 }),
  );
  const macros = ["protein", "carbohydrate", "fat"] as const;
</script>

<BVariantShell active="meal">
  {#if meal?.status === "ready" && recipe}
    <article>
      <header class="border-b border-[#181711]/40 pt-7 pb-5 sm:pt-12 sm:pb-7">
        <p
          class="font-data text-[0.7rem] font-semibold tracking-[0.15em] uppercase text-[#923b28]"
        >
          {dictionary.recipeHeading()}
        </p>
        <h1
          class="mt-3 max-w-[25ch] font-nutrition text-5xl leading-[0.98] tracking-[-0.055em] wrap-anywhere sm:text-7xl"
        >
          {recipe.names[$interfaceLanguage]}
        </h1>
        {#if source && ["https:", "http:"].includes(source.protocol) && !source.username && !source.password}
          <p class="mt-4 flex flex-wrap items-baseline gap-2">
            <span
              class="font-data text-[0.68rem] tracking-wider uppercase text-[#61594c]"
              >{dictionary.recipeSourceLabel()}</span
            ><a
              href={source.href}
              class="font-nutrition text-lg italic underline decoration-current/40 underline-offset-2 hover:text-[#923b28]"
              >{recipeSiteName(source)}</a
            >
          </p>
        {/if}
      </header>
      <div
        class="grid gap-6 py-6 sm:py-8 lg:grid-cols-[minmax(0,7fr)_minmax(0,5fr)] lg:items-start lg:gap-12"
      >
        <PrototypeImage
          imageKey={recipe.imageKey}
          alt=""
          class="aspect-[3/2] w-full bg-[#e6dfd0] object-cover"
        />
        <section
          class="min-w-0 border-t-[3px] border-current pt-2"
          aria-labelledby="recipe-data"
        >
          <h2
            id="recipe-data"
            class="font-nutrition text-3xl tracking-tight sm:text-4xl"
          >
            {dictionary.nutritionHeading()}
          </h2>
          <dl class="mt-4">
            <div
              class="flex flex-wrap items-baseline justify-between gap-x-3 border-t border-[#181711]/25 py-1.5"
            >
              <dt class="text-sm">{dictionary.quantityLabel()}</dt>
              <dd
                class="flex items-baseline gap-1 font-nutrition text-3xl tabular-nums text-[#923b28]"
              >
                <PrototypeNumberInput
                  field="quantity"
                  value={meal.portion}
                  precision={0}
                  label={dictionary.quantityLabel()}
                  oncommit={(value) =>
                    meal!.setPortion(value)
                      ? undefined
                      : {
                          field: "quantity",
                          reason: "limit",
                          maximum: meal!.maximum,
                        }}
                  onerror={(reason) => (error = reason)}
                />
                <span class="font-data text-xs text-[#61594c]"
                  >{recipe.quantity.unit}</span
                >
              </dd>
            </div>
            <div
              class="flex items-baseline justify-between border-t border-[#181711]/25 py-1.5"
            >
              <dt class="text-sm">{dictionary.caloriesLabel()}</dt>
              <dd class="font-nutrition text-2xl tabular-nums">
                {number.format(Math.round(meal.calories))}
                <small class="font-data text-xs">kcal</small>
              </dd>
            </div>
            {#each macros as field (field)}
              <div
                class="flex items-baseline justify-between border-t border-[#181711]/25 py-2"
              >
                <dt class="text-sm">
                  {nutritionFieldLabel(field, $interfaceLanguage)}
                </dt>
                <dd class="font-data text-sm">
                  {formatMacronutrientValue(
                    meal.macros[field],
                    $interfaceLanguage,
                  )}
                </dd>
              </div>
            {/each}
          </dl>
          {#if error}<p role="alert" class="mt-2 text-sm text-[#923b28]">
              {formatNutritionError(error, $interfaceLanguage)}
            </p>{/if}
        </section>
      </div>
      <section
        aria-labelledby="paper-ingredients"
        class="border-t-[3px] border-current pt-4 sm:grid sm:grid-cols-[minmax(0,1fr)_minmax(0,2fr)] sm:gap-8"
      >
        <h2
          id="paper-ingredients"
          class="mb-4 font-nutrition text-4xl leading-none tracking-[-0.045em] sm:text-5xl"
        >
          {dictionary.ingredientsHeading()}
        </h2>
        <div>
          <ul>
            {#each meal.ingredients as ingredient}
              <li
                class="grid grid-cols-[minmax(0,3fr)_minmax(0,2fr)] items-baseline gap-3 border-b border-dotted border-[#181711]/40 py-2"
              >
                <span
                  class="font-nutrition text-xl leading-tight wrap-anywhere sm:text-2xl"
                  >{ingredient.names[$interfaceLanguage]}</span
                >
                <span class="text-right font-data text-xs text-[#61594c]"
                  >{ingredient.toTaste
                    ? dictionary.toTaste()
                    : ingredient.grams !== undefined
                      ? `${number.format(ingredient.grams)} g`
                      : ingredient.amount?.[$interfaceLanguage]}</span
                >
              </li>
            {/each}
          </ul>
          {#if meal.scale !== 1}<p
              class="mt-3 max-w-prose text-sm text-[#61594c]"
            >
              {dictionary.scaledRecipeNote()}
            </p>{/if}
        </div>
      </section>
      <section
        aria-labelledby="paper-steps"
        class="mt-8 border-t-[3px] border-current pt-4 sm:mt-12"
      >
        <h2
          id="paper-steps"
          class="mb-6 font-nutrition text-4xl leading-none tracking-[-0.045em] sm:text-5xl"
        >
          {dictionary.recipeHeading()}
        </h2>
        <div
          class="[&_ol]:border-[#181711]/25 [&_ol_li]:border-[#181711]/25 [&_ol_button:hover]:bg-[#e6dfd0] [&_ol_button[aria-current=step]]:border-[#923b28] [&_ol_button[aria-current=step]]:bg-[#e6dfd0] [&_ol_button[aria-current=step]]:text-[#7f3020]"
        >
          <RecipeStepGuide {recipe} {dictionary} />
        </div>
      </section>
    </article>
  {:else}
    <section class="border-b border-current/30 py-12">
      <h1 class="mb-5 font-nutrition text-5xl tracking-tight">
        {dictionary.recipeHeading()}
      </h1>
      <p role="status">
        {meal?.status === "missing"
          ? dictionary.recipeNotFoundMessage()
          : meal?.status === "error"
            ? dictionary.recipeFailureMessage()
            : dictionary.loadingRecipeMessage()}
      </p>
      {#if meal?.status === "error"}<button
          class="mt-3 cursor-pointer text-[#923b28] underline"
          onclick={() => attempt++}>{dictionary.retryButtonLabel()}</button
        >{/if}
    </section>
  {/if}
</BVariantShell>
