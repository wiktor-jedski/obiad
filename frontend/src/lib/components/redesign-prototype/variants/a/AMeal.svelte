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
  import { currentVariantHref } from "../../variant";
  import PrototypeImage from "../../PrototypeImage.svelte";
  import PrototypeNumberInput from "../../PrototypeNumberInput.svelte";
  import AVariantShell from "./AVariantShell.svelte";

  let { id }: { id: number } = $props();
  let meal = $state.raw<MealState>();
  let error = $state.raw<NutritionEditError>();
  const dictionary = $derived(getDictionary($interfaceLanguage));
  const recipe = $derived(meal?.recipe);
  const source = $derived(recipe ? URL.parse(recipe.source) : null);
  const grams = $derived(
    new Intl.NumberFormat($interfaceLanguage, { maximumSignificantDigits: 4 }),
  );

  $effect(() => {
    meal = createMealState(id);
    error = undefined;
  });
</script>

<svelte:head
  ><title
    >{recipe?.names[$interfaceLanguage] ?? dictionary.recipeHeading()} · obiad</title
  ></svelte:head
>

<AVariantShell active="meal">
  {#if !meal || meal.status === "loading"}
    <p role="status" class="my-12 flex items-center gap-3 text-dark-secondary">
      <span
        aria-hidden="true"
        class="size-4 rounded-full border-2 border-current border-r-transparent motion-safe:animate-spin"
      ></span>{dictionary.loadingRecipeMessage()}
    </p>
  {:else if meal.status !== "ready" || !recipe}
    <div class="py-16">
      <h1 class="text-3xl font-semibold">
        {meal.status === "error"
          ? dictionary.recipeFailureMessage()
          : dictionary.recipeNotFoundMessage()}
      </h1>
      {#if meal.status === "error"}<button
          type="button"
          class="mt-5 cursor-pointer rounded-full bg-dark-secondary px-5 py-2 text-dark-text-on-bright"
          onclick={() => window.location.reload()}
          >{dictionary.retryButtonLabel()}</button
        >
      {:else}<a
          href={currentVariantHref("/")}
          class="mt-5 inline-block text-dark-secondary underline underline-offset-4"
          >{dictionary.searchLabel()}</a
        >{/if}
    </div>
  {:else}
    <section
      class="my-6 flex flex-col-reverse justify-between gap-5 rounded-[28px] border border-[#405b45] bg-[#192d1f] p-5 sm:my-8 sm:flex-row sm:items-center sm:p-8 lg:p-10"
    >
      <div class="min-w-0">
        <p class="flex items-center gap-2 text-sm text-dark-secondary">
          <span aria-hidden="true" class="size-2 rounded-full bg-dark-primary"
          ></span>{dictionary.recipeHeading()}
        </p>
        <h1
          class="mt-3 max-w-[19ch] text-4xl leading-none font-semibold tracking-[-0.06em] wrap-anywhere sm:text-5xl lg:text-6xl"
        >
          {recipe.names[$interfaceLanguage]}
        </h1>
        {#if source && ["https:", "http:"].includes(source.protocol) && !source.username && !source.password}
          <p class="mt-4 text-sm text-[#bdcbbf]">
            {dictionary.recipeSourceLabel()}:
            <a
              href={source.href}
              class="text-dark-secondary underline decoration-dark-secondary/40 underline-offset-4"
              >{recipeSiteName(source)}</a
            >
          </p>
        {/if}
      </div>
      <PrototypeImage
        imageKey={recipe.imageKey}
        alt=""
        class="size-24 shrink-0 rounded-[20px] bg-[#253b2b] object-cover sm:size-40 lg:size-48"
      />
    </section>
    <section
      class="mb-8 rounded-[24px] border border-[#344036] bg-dark-surface p-5 sm:p-7"
      aria-labelledby="a-meal-nutrition"
    >
      <div class="flex flex-wrap items-baseline justify-between gap-3">
        <h2 id="a-meal-nutrition" class="text-2xl font-semibold tracking-tight">
          {dictionary.nutritionHeading()}
        </h2>
        <p
          class="flex items-baseline gap-2 rounded-full border border-[#4c654f] px-3 py-1 text-sm text-dark-secondary"
        >
          {dictionary.quantityLabel()}
          <span class="font-data"
            ><PrototypeNumberInput
              field="quantity"
              value={meal.portion}
              precision={0}
              label={dictionary.quantityLabel()}
              onerror={(reason) => (error = reason)}
              oncommit={(value) =>
                meal!.setPortion(value)
                  ? undefined
                  : {
                      field: "quantity",
                      reason: "limit",
                      maximum: meal!.maximum,
                    }}
            />
            {recipe.quantity.unit}</span
          >
        </p>
      </div>
      {#if error}<p role="alert" class="mt-3 text-sm text-[#ffb8aa]">
          {formatNutritionError(error, $interfaceLanguage)}
        </p>{/if}
      <dl
        class="mt-5 grid grid-cols-2 gap-4 border-t border-[#344036] pt-5 sm:grid-cols-4"
      >
        <div>
          <dt class="text-sm text-[#b8c5b8]">{dictionary.caloriesLabel()}</dt>
          <dd class="mt-1 font-nutrition text-3xl">
            {meal.calories} <span class="font-ui text-xs">kcal</span>
          </dd>
        </div>
        {#each ["protein", "carbohydrate", "fat"] as const as field (field)}
          <div>
            <dt class="text-sm text-[#b8c5b8]">
              {nutritionFieldLabel(field, $interfaceLanguage)}
            </dt>
            <dd class="mt-1 font-nutrition text-3xl">
              {formatMacronutrientValue(meal.macros[field], $interfaceLanguage)}
            </dd>
          </div>
        {/each}
      </dl>
    </section>
    <div
      class="grid gap-8 lg:grid-cols-[minmax(0,0.82fr)_minmax(0,1.58fr)] lg:gap-10"
    >
      <section>
        <h2 class="mb-4 text-3xl font-semibold tracking-[-0.055em]">
          {dictionary.ingredientsHeading()}
        </h2>
        <ul class="divide-y divide-[#354236] border-y border-[#354236]">
          {#each meal.ingredients as ingredient}
            <li class="flex items-baseline justify-between gap-4 py-3.5">
              <span>{ingredient.names[$interfaceLanguage]}</span><span
                class="text-right text-sm text-dark-secondary"
                >{ingredient.grams !== undefined
                  ? `${grams.format(ingredient.grams)} g`
                  : (ingredient.amount?.[$interfaceLanguage] ??
                    dictionary.toTaste())}</span
              >
            </li>
          {/each}
        </ul>
        {#if meal.scale !== 1}<p
            class="mt-4 text-sm leading-relaxed text-dark-text-muted"
          >
            {dictionary.scaledRecipeNote()}
          </p>{/if}
      </section>
      <section class="min-w-0">
        <h2 class="mb-4 text-3xl font-semibold tracking-[-0.055em]">
          {dictionary.recipeHeading()}
        </h2>
        <div
          class="rounded-[24px] border border-[#344036] bg-dark-surface p-3 sm:p-6 [&_[role=group]]:scroll-mt-20"
        >
          {#key recipe.id}<RecipeStepGuide {recipe} {dictionary} />{/key}
        </div>
      </section>
    </div>
  {/if}
</AVariantShell>
