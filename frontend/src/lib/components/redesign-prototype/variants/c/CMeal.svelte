<script lang="ts">
  import {
    formatNutritionError,
    nutritionFieldLabel,
    type NutritionEditError,
  } from "../../../../nutritionEditing";
  import { getDictionary } from "../../../../i18n";
  import { interfaceLanguage } from "../../../../interfaceLanguage";
  import { recipeSiteName } from "../../../../recipeSources";
  import { createMealState, type MealState } from "../../mealState.svelte";
  import { prototypeLabels } from "../../labels";
  import PrototypeImage from "../../PrototypeImage.svelte";
  import PrototypeNumberInput from "../../PrototypeNumberInput.svelte";
  import RecipeStepGuide from "../../../RecipeStepGuide.svelte";
  import CVariantShell from "./CVariantShell.svelte";

  let { id }: { id: number } = $props();
  const dictionary = $derived(getDictionary($interfaceLanguage));
  const labels = $derived(prototypeLabels($interfaceLanguage));
  const number = $derived(
    new Intl.NumberFormat($interfaceLanguage, { maximumSignificantDigits: 6 }),
  );
  const nutrients = ["protein", "carbohydrate", "fat"] as const;
  let meal = $state.raw<MealState>();
  let error = $state<NutritionEditError>();

  function load(): void {
    error = undefined;
    meal = createMealState(id);
  }

  $effect(() => {
    load();
  });
  const recipe = $derived(meal?.recipe);
  const source = $derived(recipe ? URL.parse(recipe.source) : null);
</script>

<svelte:head
  ><title
    >{recipe?.names[$interfaceLanguage] ?? dictionary.recipeHeading()} · obiad</title
  ></svelte:head
>
<CVariantShell active="meal">
  {#if meal?.status === "ready" && recipe}
    <header
      class="grid items-stretch border-y border-white/15 bg-[#101214] sm:grid-cols-[10rem_minmax(0,1fr)] lg:grid-cols-[13rem_minmax(0,1fr)]"
    >
      <div
        class="flex h-32 items-center justify-center bg-[#1a1d1e] bg-[radial-gradient(#52575a_0.7px,transparent_0.7px)] [background-size:9px_9px] sm:h-auto"
      >
        <PrototypeImage
          imageKey={recipe.imageKey}
          alt=""
          class="max-h-44 max-w-full object-contain p-2"
        />
      </div>
      <div class="min-w-0 p-4 sm:px-6 sm:py-5">
        <p class="text-[10px] tracking-[0.13em] text-[#ffb86c] uppercase">
          {dictionary.recipeHeading()} / #{recipe.id}
        </p>
        <h1
          class="mt-2 text-3xl leading-tight font-medium tracking-[-0.075em] wrap-anywhere lg:text-5xl"
        >
          {recipe.names[$interfaceLanguage]}
        </h1>
        <dl
          class="mt-4 flex flex-wrap gap-x-9 gap-y-3 border-t border-white/10 pt-3 text-xs"
        >
          {#if source && ["https:", "http:"].includes(source.protocol) && !source.username && !source.password}
            <div>
              <dt
                class="mb-1 text-[10px] tracking-wider text-[#aeb3b6] uppercase"
              >
                {labels.source}
              </dt>
              <dd>
                <a
                  href={source.href}
                  class="underline decoration-white/35 underline-offset-4 hover:text-[#ffb86c]"
                  >{recipeSiteName(source)} ↗</a
                >
              </dd>
            </div>
          {/if}
          <div>
            <dt
              class="mb-1 text-[10px] tracking-wider text-[#aeb3b6] uppercase"
            >
              {labels.yieldLabel}
            </dt>
            <dd>
              {number.format(recipe.quantity.value)}
              {recipe.quantity.unit}
            </dd>
          </div>
          <div>
            <dt
              class="mb-1 text-[10px] tracking-wider text-[#aeb3b6] uppercase"
            >
              {dictionary.quantityLabel()}
            </dt>
            <dd class="text-[#ffb86c]">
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
                onerror={(value) => (error = value)}
              />
              {recipe.quantity.unit}
            </dd>
          </div>
        </dl>
        {#if error}<p role="alert" class="mt-3 text-xs text-[#ffb86c]">
            {formatNutritionError(error, $interfaceLanguage)}
          </p>{/if}
      </div>
    </header>
    <div
      class="mt-6 grid items-start gap-6 lg:grid-cols-[minmax(16rem,0.38fr)_minmax(0,1fr)] lg:gap-8"
    >
      <div class="grid gap-6 sm:grid-cols-2 lg:grid-cols-1">
        <section>
          <h2
            class="border-y border-white/20 bg-[#181a1b] px-3 py-2.5 text-xs tracking-[0.14em] uppercase"
          >
            {dictionary.nutritionHeading()}
          </h2>
          <table class="w-full text-xs">
            <caption class="sr-only">{dictionary.nutritionHeading()}</caption
            ><tbody>
              <tr class="h-9 border-b border-white/15 text-[#ffb86c]"
                ><th scope="row" class="px-3 text-left font-medium"
                  >{dictionary.caloriesLabel()}</th
                ><td class="px-3 text-right"
                  >{number.format(meal.calories)} kcal</td
                ></tr
              >
              {#each nutrients as nutrient (nutrient)}<tr
                  class="h-9 border-b border-white/10"
                  ><th
                    scope="row"
                    class="px-3 text-left font-normal text-[#b3b7ba]"
                    >{nutritionFieldLabel(nutrient, $interfaceLanguage)}</th
                  ><td class="px-3 text-right"
                    >{number.format(meal.macros[nutrient])} g</td
                  ></tr
                >{/each}
            </tbody>
          </table>
        </section>
        <section>
          <h2
            class="flex justify-between gap-2 border-y border-white/20 bg-[#181a1b] px-3 py-2.5 text-xs tracking-[0.14em] uppercase"
          >
            {dictionary.ingredientsHeading()}<span class="text-[#ffb86c]"
              >[{meal.ingredients.length}]</span
            >
          </h2>
          <ul class="text-xs">
            {#each meal.ingredients as item}
              <li
                class="grid grid-cols-[minmax(0,1fr)_auto] items-baseline gap-2 border-b border-white/10 px-3 py-2 leading-5"
              >
                <span class="wrap-anywhere"
                  >{item.names[$interfaceLanguage]}</span
                ><span class="max-w-32 text-right text-[#b3b7ba]"
                  >{item.grams !== undefined
                    ? `${number.format(item.grams)} g`
                    : (item.amount?.[$interfaceLanguage] ??
                      dictionary.toTaste())}</span
                >
              </li>
            {/each}
          </ul>
        </section>
      </div>
      <section class="min-w-0">
        <h2
          class="mb-3 flex justify-between gap-2 border-y border-white/20 bg-[#181a1b] px-3 py-2.5 text-xs tracking-[0.14em] uppercase"
        >
          {dictionary.recipeHeading()}<span class="text-[#ffb86c]"
            >[{recipe.steps.length}]</span
          >
        </h2>
        {#if meal.scale !== 1}<p
            class="mb-3 border-l-2 border-[#ffb86c] pl-3 font-ui text-sm text-[#c2c6c8]"
          >
            {dictionary.scaledRecipeNote()}
          </p>{/if}
        <RecipeStepGuide {recipe} {dictionary} />
      </section>
    </div>
  {:else if meal?.status === "missing"}
    <h1 class="border-y border-white/15 py-6 text-lg">
      {dictionary.recipeNotFoundMessage()}
    </h1>
  {:else if meal?.status === "error"}
    <div
      class="flex flex-wrap items-center gap-4 border-y border-white/15 py-6"
    >
      <p role="alert">{dictionary.recipeFailureMessage()}</p>
      <button
        class="cursor-pointer border border-[#ffb86c]/60 px-3 py-2 text-sm text-[#ffb86c]"
        onclick={load}>{dictionary.retryButtonLabel()}</button
      >
    </div>
  {:else}
    <p
      role="status"
      class="flex items-center gap-3 border-y border-white/15 py-6 text-sm"
    >
      <span class="h-1 w-6 bg-[#ffb86c] motion-safe:animate-pulse"
      ></span>{dictionary.loadingRecipeMessage()}
    </p>
  {/if}
</CVariantShell>
