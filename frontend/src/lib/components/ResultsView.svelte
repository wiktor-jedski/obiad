<script lang="ts">
  import { onDestroy, onMount, tick, untrack } from "svelte";
  import type { SubstituteSearchResponse } from "../../client/types.gen";
  import type {
    InteractionState,
    EmptyInteractionState,
    QuantityUnit,
  } from "../interactionState";
  import { interfaceLanguage } from "../interfaceLanguage";
  import { getDictionary } from "../i18n";
  import { projectSubstitutePage } from "../substituteProjection";
  import {
    formatNutritionError,
    nutritionFieldLabel,
    type NutritionEditError,
    type NutritionField,
  } from "../nutritionEditing";
  import CardReveal from "./CardReveal.svelte";
  import FoodCard from "./FoodCard.svelte";
  import NutritionValueEditor from "./NutritionValueEditor.svelte";
  import { selectionFromCatalog } from "../catalogSelection";
  import { PROFILE_SELECTED_FOOD_ID } from "../substitutionSearch";
  import {
    registerSearchReturnProvider,
    saveSearchReturn,
    type SearchReturn,
  } from "../searchReturn";

  let {
    interaction,
    restored,
    response,
    locked,
    onmore,
    onretry,
  }: {
    interaction: Exclude<InteractionState, EmptyInteractionState>;
    restored?: SearchReturn;
    response: SubstituteSearchResponse | undefined;
    locked: boolean;
    onmore: () => void;
    onretry: () => void;
  } = $props();

  const initial = untrack(() => restored);
  let pages = $state.raw<SubstituteSearchResponse[]>(initial?.pages ?? []);
  let enteredBaseQuantity = $state(initial?.enteredBaseQuantity);
  let chosenUnit: QuantityUnit | undefined = $state(initial?.chosenUnit);
  let editorError: NutritionEditError | undefined = $state();
  let showLoadingCard = $state(false);
  let minimumElapsed = $state(false);
  let loadingFrame = 0;
  let loadingTimer = 0;
  let destroyed = false;
  let sentinel: HTMLDivElement | undefined = $state();
  let selectedHeading: HTMLHeadingElement | undefined = $state();
  let zeroMessage: HTMLParagraphElement | undefined = $state();

  const dictionary = $derived(getDictionary($interfaceLanguage));
  const errorMessage = $derived(
    formatNutritionError(editorError, $interfaceLanguage),
  );
  const selectedFood = $derived(pages[0]?.selectedFood);
  const selected = $derived(
    interaction.selected.kind === "catalog" &&
      selectedFood !== undefined &&
      selectedFood.foodObjectId === interaction.selected.foodObjectId
      ? selectionFromCatalog(
          selectedFood,
          interaction.selected.capturedLanguage,
        )
      : interaction.selected,
  );
  const selectedName = $derived(
    interaction.selected.kind === "catalog"
      ? interaction.selected.names[$interfaceLanguage]
      : dictionary.yourMealLabel(),
  );

  function responseMatchesSelected(
    candidate: SubstituteSearchResponse,
  ): boolean {
    if (interaction.selected.kind === "catalog") {
      return (
        candidate.selectedFood.foodObjectId ===
        interaction.selected.foodObjectId
      );
    }
    return candidate.selectedFood.foodObjectId === PROFILE_SELECTED_FOOD_ID;
  }
  const latest = $derived(pages.at(-1));
  const items = $derived(pages.flatMap((page) => page.items));
  const baseOption = $derived(
    selected.allowedQuantities.find((option) => option.unit !== "serving")!,
  );
  const availableUnits = $derived(
    selected.allowedQuantities.toSorted(
      (a, b) => Number(a.unit === "serving") - Number(b.unit === "serving"),
    ),
  );
  const baseQuantity = $derived(
    enteredBaseQuantity ??
      selected.quantity.value *
        (selected.quantity.unit === "serving"
          ? (selectedFood?.serving ?? 1)
          : 1),
  );
  const displayUnit = $derived(chosenUnit ?? selected.quantity.unit);
  const quantity = $derived({
    value:
      displayUnit === "serving"
        ? baseQuantity / (selectedFood?.serving ?? 1)
        : baseQuantity,
    unit: displayUnit,
  });
  const projection = $derived(
    selectedFood
      ? projectSubstitutePage(selectedFood, items, {
          value: baseQuantity,
          unit: selectedFood.baseUnit,
        })
      : undefined,
  );
  const selectedCard = $derived(
    selectedFood && projection
      ? {
          ...selectedFood,
          quantity,
          calories: projection.inputCalories,
          macronutrients: projection.inputMacronutrients,
        }
      : undefined,
  );

  $effect(() => {
    if (!response || !responseMatchesSelected(response)) return;
    const previous = untrack(() => pages);
    if (previous[response.pageIndex] === response) return;
    if (response.pageIndex > 0 && showLoadingCard && !minimumElapsed) return;
    pages = [...previous.slice(0, response.pageIndex), response];
    showLoadingCard = false;
    if (response.pageIndex === 0) {
      const empty = response.items.length === 0;
      void tick().then(() => {
        if (destroyed) return;
        if (empty) zeroMessage?.focus();
        else selectedHeading?.focus();
      });
    }
  });

  $effect(() => {
    if (showLoadingCard && minimumElapsed && interaction.name === "moreFailure")
      showLoadingCard = false;
  });

  $effect(() => {
    if (
      !sentinel ||
      !latest?.hasMore ||
      locked ||
      showLoadingCard ||
      interaction.name !== "results"
    )
      return;
    const observer = new IntersectionObserver((entries) => {
      if (entries.some((entry) => entry.isIntersecting)) requestMore();
    });
    observer.observe(sentinel);
    return () => observer.disconnect();
  });

  function currentSearchReturn(): SearchReturn | undefined {
    const last = pages.at(-1);
    if (!last) return;
    // SAFETY: $state.snapshot preserves the SearchReturn snapshot shape.
    return $state.snapshot({
      interaction: {
        ...interaction,
        name:
          interaction.name === "moreFailure"
            ? "moreFailure"
            : last.totalEligibleCount === 0
              ? "zeroResults"
              : "results",
        pageIndex: last.pageIndex,
        focused: false,
      },
      pages,
      enteredBaseQuantity,
      chosenUnit,
      scrollY: window.scrollY,
    }) as SearchReturn;
  }

  onMount(() => {
    const unregister = registerSearchReturnProvider(currentSearchReturn);
    if (!initial) return unregister;
    const frame = requestAnimationFrame(() =>
      window.scrollTo(0, initial.scrollY),
    );
    return () => {
      unregister();
      cancelAnimationFrame(frame);
    };
  });
  onDestroy(() => {
    destroyed = true;
    cancelAnimationFrame(loadingFrame);
    clearTimeout(loadingTimer);
  });

  function requestMore(): void {
    if (
      showLoadingCard ||
      locked ||
      (interaction.name !== "results" && interaction.name !== "moreFailure")
    )
      return;
    showLoadingCard = true;
    minimumElapsed = false;
    // Start the minimum interval after the loading card paints.
    loadingFrame = requestAnimationFrame(() => {
      loadingFrame = requestAnimationFrame(() => {
        loadingTimer = window.setTimeout(() => {
          minimumElapsed = true;
        }, 1000);
      });
    });
    onmore();
  }

  function fieldBasis(field: NutritionField): number {
    if (!selectedFood) return 0;
    if (field === "quantity")
      return 100 / (displayUnit === "serving" ? selectedFood.serving! : 1);
    const profile = selectedFood.macroProfile;
    return field === "calories"
      ? 4 * profile.protein + 4 * profile.carbohydrate + 9 * profile.fat
      : profile[field];
  }

  function commitField(
    field: NutritionField,
    value: number,
  ): NutritionEditError | undefined {
    const maximum =
      field === "quantity"
        ? availableUnits.find((option) => option.unit === displayUnit)!
            .maximumValue
        : (baseOption.maximumValue * fieldBasis(field)) / 100;
    const nextBaseQuantity =
      field === "quantity"
        ? value * (displayUnit === "serving" ? selectedFood!.serving! : 1)
        : (value * 100) / fieldBasis(field);
    if (
      !Number.isFinite(nextBaseQuantity) ||
      nextBaseQuantity <= 0 ||
      value > maximum
    ) {
      return { field, reason: "limit", maximum };
    }
    enteredBaseQuantity = nextBaseQuantity;
  }

  function switchUnit(): void {
    chosenUnit = displayUnit === "serving" ? baseOption.unit : "serving";
    editorError = undefined;
  }
</script>

{#snippet numberEditor(field: NutritionField, value: number)}
  <NutritionValueEditor
    {field}
    label={nutritionFieldLabel(field, $interfaceLanguage)}
    {value}
    precision={field === "quantity"
      ? displayUnit === "serving"
        ? 2
        : 0
      : field === "calories"
        ? 0
        : 1}
    language={$interfaceLanguage}
    readonly={fieldBasis(field) === 0}
    oncommit={(next) => commitField(field, next)}
    onerror={(error) => {
      editorError = error;
    }}
  />
{/snippet}

{#snippet portionEditor()}
  <div class="flex min-w-0 items-center gap-1">
    {@render numberEditor("quantity", quantity.value)}
    <span>{displayUnit === "serving" ? "ea" : displayUnit}</span>
  </div>
{/snippet}

{#snippet unitToggle()}
  <button
    type="button"
    data-unit-toggle
    aria-label={dictionary.servingsLabel()}
    aria-pressed={displayUnit === "serving"}
    onclick={switchUnit}
    class="group/unit relative inline-flex shrink-0 cursor-pointer items-center rounded-full border border-dark-secondary/40 bg-dark-background p-0.5 outline-none focus-visible:outline-2 focus-visible:outline-solid focus-visible:outline-offset-2 focus-visible:outline-dark-primary"
  >
    <span
      aria-hidden="true"
      class="pointer-events-none absolute top-0.5 left-0.5 size-8 rounded-full bg-dark-primary motion-safe:transition-transform motion-safe:duration-200 lg:size-9 {displayUnit ===
      'serving'
        ? 'translate-x-8 lg:translate-x-9'
        : ''}"
    ></span>
    {#each availableUnits as option (option.unit)}
      <span
        aria-hidden="true"
        data-unit={option.unit}
        class="relative z-10 flex size-8 items-center justify-center rounded-full lg:size-9 {displayUnit ===
        option.unit
          ? 'text-dark-text-on-bright group-hover/unit:text-dark-surface'
          : 'text-dark-text-muted group-hover/unit:text-dark-secondary'}"
        >{option.unit === "serving" ? "ea" : option.unit}</span
      >
    {/each}
  </button>
{/snippet}

<div class="mx-auto mt-10 max-w-[920px] pb-12 text-dark-text-primary">
  <section aria-labelledby="selected-food-heading">
    <h2
      id="selected-food-heading"
      bind:this={selectedHeading}
      data-selected-food-heading
      tabindex="-1"
      class="mb-5 text-center text-xl font-semibold focus:outline-none"
    >
      {dictionary.selectedFoodLabel()}
    </h2>
    {#if selectedCard}
      <FoodCard
        food={selectedCard}
        onopenrecipe={interaction.selected.kind === "catalog"
          ? saveSearchReturn
          : undefined}
        language={$interfaceLanguage}
        editor={portionEditor}
        nutritionEditor={numberEditor}
        titleControl={availableUnits.length > 1 ? unitToggle : undefined}
      />
      {#if editorError}
        <p
          id="nutrition-edit-error"
          data-validation-error
          role="status"
          class="mt-3 text-sm text-dark-error"
        >
          {errorMessage}
        </p>
      {/if}
    {:else if interaction.name !== "newSearchFailure"}
      <CardReveal ready={false} label={dictionary.loadingNutritionValues()} />
    {:else}
      <h3 class="text-center text-lg font-semibold">
        {selectedName}
      </h3>
    {/if}
  </section>

  {#if projection}
    <section
      data-result-region
      aria-labelledby="substitutions-heading"
      class="mt-10"
    >
      <h2
        id="substitutions-heading"
        data-substitutions-heading
        class="mb-5 text-center text-xl font-semibold"
      >
        {dictionary.foundSubstitutionsHeading()}
      </h2>
      {#if projection.items.length > 0}
        <div data-result-grid class="grid gap-8">
          {#each projection.items as item, index (item.foodObjectId)}
            <FoodCard
              food={{ ...item, quantity: item.matchedQuantity }}
              onopenrecipe={saveSearchReturn}
              language={$interfaceLanguage}
              rank={index}
            />
          {/each}
        </div>
      {:else}
        <p
          bind:this={zeroMessage}
          data-zero-result-message
          tabindex="-1"
          class="text-center text-base text-dark-text-muted focus:outline-none"
        >
          {dictionary.zeroResultsMessage()}
        </p>
      {/if}
    </section>
  {/if}

  <div
    bind:this={sentinel}
    data-pagination-sentinel
    class="mt-8 grid min-h-16 place-items-center"
  >
    {#if showLoadingCard || interaction.name === "loadingMore"}
      <div data-pagination-card role="status" class="w-full">
        <CardReveal ready={false} label={dictionary.loadingNutritionValues()} />
      </div>
    {:else}
      {#if latest?.hasMore}
        <!-- Keep the same scroll range before loading and after a failed request. -->
        <div
          class="loading-card-space col-start-1 row-start-1"
          aria-hidden="true"
        ></div>
      {/if}
      {#if interaction.name === "moreFailure" || interaction.name === "newSearchFailure"}
        <div
          data-failure-region
          class="col-start-1 row-start-1 flex flex-col items-center gap-3"
        >
          <p
            data-retry-message
            role="status"
            class="text-center text-sm text-dark-error"
          >
            {dictionary.retryMessage()}
          </p>
          <button
            type="button"
            aria-disabled={locked}
            onclick={() => {
              if (!locked) {
                if (interaction.name === "moreFailure") requestMore();
                else onretry();
              }
            }}
            class="min-h-11 rounded border border-dark-secondary px-4 text-sm transition-colors duration-200 hover:text-dark-secondary focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-dark-primary aria-disabled:cursor-not-allowed aria-disabled:opacity-50"
          >
            {dictionary.retryButtonLabel()}
          </button>
        </div>
      {:else if latest && !latest.hasMore && projection && projection.items.length > 0}
        <p class="text-sm text-dark-text-muted">
          {dictionary.endOfResultsMessage()}
        </p>
      {/if}
    {/if}
  </div>
</div>
