<script lang="ts">
  import {
    formatFoodQuantityValue,
    formatMacronutrientValue,
    getDictionary,
  } from "../../../../i18n";
  import { interfaceLanguage } from "../../../../interfaceLanguage";
  import { nutritionFieldLabel } from "../../../../nutritionEditing";
  import { hasMealRecipe } from "../../../../recipes";
  import { prototypeLabels } from "../../labels";
  import {
    prototypeSession as session,
    type PrototypeSelected,
    type PrototypeSubstitute,
  } from "../../prototypeState.svelte";
  import type { SearchSession } from "../../searchSession.svelte";
  import { currentVariantHref } from "../../variant";
  import PrototypeImage from "../../PrototypeImage.svelte";
  import PrototypeNumberInput from "../../PrototypeNumberInput.svelte";
  import { searchField } from "./AHome.svelte";
  import AVariantShell from "./AVariantShell.svelte";

  let { search }: { search: SearchSession } = $props();
  const dictionary = $derived(getDictionary($interfaceLanguage));
  const labels = $derived(prototypeLabels($interfaceLanguage));
  const error = $derived(session.message($interfaceLanguage));
  const selected = $derived(session.selected);
</script>

<svelte:head
  ><title>{dictionary.foundSubstitutionsHeading()} · obiad</title></svelte:head
>

{#snippet name(food: PrototypeSelected | PrototypeSubstitute)}
  {#if hasMealRecipe(food.foodObjectId, food.names)}
    <a
      class="underline decoration-dark-secondary/40 decoration-1 underline-offset-4 hover:text-dark-secondary hover:decoration-current"
      href={currentVariantHref(`/meals/${food.foodObjectId}`)}
      >{food.names[$interfaceLanguage]}</a
    >
  {:else}{food.names[$interfaceLanguage]}{/if}
{/snippet}

{#snippet spinner()}
  <span
    aria-hidden="true"
    class="inline-block size-4 rounded-full border-2 border-current border-r-transparent motion-safe:animate-spin"
  ></span>
{/snippet}

{#snippet substitute(food: PrototypeSubstitute)}
  <article
    class="h-full rounded-[24px] border border-[#344036] bg-dark-surface p-5 sm:p-6"
  >
    <div class="flex items-center gap-4">
      <PrototypeImage
        imageKey={food.imageKey}
        alt=""
        class="size-16 shrink-0 rounded-2xl bg-[#28332b] object-cover sm:size-20"
      />
      <div class="min-w-0">
        <p class="font-data text-xs text-[#b8c5b8]">
          {formatFoodQuantityValue(food.portion, $interfaceLanguage)}
        </p>
        <h3
          class="mt-1 text-[1.35rem] leading-tight font-semibold tracking-tight wrap-anywhere sm:text-2xl"
        >
          {@render name(food)}
        </h3>
      </div>
    </div>
    <div
      class="mt-5 flex flex-wrap items-baseline justify-between gap-2 border-y border-[#354037] py-3"
    >
      <span
        class="font-nutrition text-3xl leading-none"
        aria-label={`${dictionary.caloriesLabel()}: ${food.calories} kcal`}
        >{food.calories}
        <span class="font-ui text-xs text-[#bcc6ba]">kcal</span></span
      >
      <span class="inline-flex items-center gap-2 text-sm text-dark-secondary"
        ><svg
          aria-hidden="true"
          class="size-4 -rotate-90"
          viewBox="0 0 20 20"
          fill="none"
          ><circle
            cx="10"
            cy="10"
            r="7"
            stroke="#485548"
            stroke-width="3"
          /><circle
            cx="10"
            cy="10"
            r="7"
            stroke="currentColor"
            stroke-width="3"
            pathLength="100"
            stroke-dasharray={`${food.similarityPercent} 100`}
          /></svg
        >{dictionary.similarityLabel()}
        <b class="font-data text-xs">{food.similarityPercent}%</b></span
      >
    </div>
    <dl class="mt-4 grid grid-cols-3 gap-x-1.5">
      {#each ["protein", "carbohydrate", "fat"] as const as field (field)}
        <div>
          <dt class="text-xs text-[#b7c2b6]">
            {nutritionFieldLabel(field, $interfaceLanguage)}
          </dt>
          <dd class="mt-1 font-nutrition text-lg">
            {formatMacronutrientValue(food.macros[field], $interfaceLanguage)}
          </dd>
        </div>
      {/each}
    </dl>
  </article>
{/snippet}

<AVariantShell active="results">
  <div class="my-6 max-w-2xl sm:my-8">
    {@render searchField(search, $interfaceLanguage)}
  </div>
  {#if selected}
    <section
      aria-label={dictionary.selectedFoodLabel()}
      class="rounded-[28px] border border-[#45664b] bg-[#192d1f] p-5 sm:p-8"
    >
      <div
        class="flex flex-col-reverse justify-between gap-4 sm:flex-row sm:items-center"
      >
        <div class="min-w-0">
          <p
            class="flex items-center gap-2 text-sm font-medium text-dark-secondary"
          >
            <span class="size-2 rounded-full bg-dark-primary" aria-hidden="true"
            ></span>{dictionary.selectedFoodLabel()}
          </p>
          <h1
            class="mt-3 max-w-[22ch] text-4xl leading-[1.04] font-semibold tracking-[-0.06em] wrap-anywhere sm:text-5xl lg:text-6xl"
          >
            {@render name(selected)}
          </h1>
        </div>
        <PrototypeImage
          imageKey={selected.imageKey}
          alt=""
          class="size-20 shrink-0 rounded-[20px] bg-[#253b2b] object-cover sm:size-32"
        />
      </div>
      <div class="mt-6 border-t border-[#425b46] pt-5">
        <div class="flex flex-wrap items-center justify-between gap-3">
          <h2 class="text-lg font-semibold">{dictionary.nutritionHeading()}</h2>
          {#if session.availableUnits.length > 1}
            <div
              role="group"
              aria-label={dictionary.unitLabel()}
              class="inline-flex rounded-full border border-[#526a55] p-0.5"
            >
              {#each session.availableUnits as option (option.unit)}
                <button
                  type="button"
                  aria-pressed={session.displayUnit === option.unit}
                  onclick={() => session.switchUnit(option.unit)}
                  class="cursor-pointer rounded-full px-3 py-1 text-sm {option.unit ===
                  session.displayUnit
                    ? 'bg-dark-secondary text-dark-text-on-bright'
                    : 'hover:bg-dark-secondary/10'}"
                  >{option.unit === "serving"
                    ? dictionary.servingUnit()
                    : option.unit}</button
                >
              {/each}
            </div>
          {/if}
        </div>
        <dl class="mt-4 grid grid-cols-2 gap-x-3 gap-y-4 sm:grid-cols-5">
          {#each session.fields as field (field.field)}
            {@const label = nutritionFieldLabel(
              field.field,
              $interfaceLanguage,
            )}
            <div class="min-w-0">
              <dt class="text-sm text-[#c1cdbf]">{label}</dt>
              <dd
                class="mt-0.5 flex flex-wrap items-baseline gap-x-1.5 font-nutrition text-3xl leading-tight text-white"
              >
                <PrototypeNumberInput
                  {...field}
                  {label}
                  oncommit={(value) => session.commit(field.field, value)}
                  onerror={(reason) => (session.editorError = reason)}
                />
                <span class="font-ui text-xs text-[#c1cdbf]"
                  >{field.field === "quantity"
                    ? session.displayUnit === "serving"
                      ? dictionary.servingUnit()
                      : session.displayUnit
                    : field.field === "calories"
                      ? "kcal"
                      : "g"}</span
                >
              </dd>
            </div>
          {/each}
        </dl>
        {#if error}<p role="alert" class="mt-4 text-sm text-[#ffb8aa]">
            {error}
          </p>{/if}
      </div>
    </section>
  {/if}
  <section class="my-8 sm:my-12" aria-labelledby="a-results-heading">
    <div class="mb-5 flex items-center gap-3">
      <svelte:element
        this={selected ? "h2" : "h1"}
        id="a-results-heading"
        class="text-3xl font-semibold tracking-[-0.055em] sm:text-4xl"
        >{dictionary.foundSubstitutionsHeading()}</svelte:element
      >
      {#if selected}<span
          class="rounded-full border border-[#4c5d4e] px-2.5 py-0.5 font-data text-sm text-dark-secondary"
          >{session.totalCount}</span
        >{/if}
    </div>
    {#if session.substitutes.length}
      <ul class="grid gap-4 lg:grid-cols-2">
        {#each session.substitutes as food (food.foodObjectId)}<li
            class="min-w-0"
          >
            {@render substitute(food)}
          </li>{/each}
      </ul>
    {/if}
    {#if session.status === "loading"}
      <p
        role="status"
        class="flex items-center gap-3 rounded-3xl bg-dark-surface p-6 text-dark-secondary"
      >
        {@render spinner()}{labels.loadingResults}
      </p>
    {:else if session.status === "error"}
      <div
        class="my-5 flex flex-wrap items-center gap-4 rounded-3xl border border-white/10 bg-dark-surface p-5"
      >
        <p role="alert">{dictionary.retryMessage()}</p>
        <button
          type="button"
          class="cursor-pointer rounded-full bg-dark-secondary px-5 py-2 font-semibold text-dark-text-on-bright hover:bg-dark-primary"
          onclick={() => session.retry()}
          >{dictionary.retryButtonLabel()}</button
        >
      </div>
    {:else if session.status === "empty"}
      <p role="status" class="rounded-3xl bg-dark-surface p-6 text-[#c0cdbf]">
        {dictionary.zeroResultsMessage()}
      </p>
    {:else if session.status === "idle"}
      <p class="text-dark-text-muted">{labels.heroSubline}</p>
    {:else if session.hasMore}
      <div class="mt-7 text-center">
        <button
          type="button"
          disabled={session.loadingMore}
          aria-busy={session.loadingMore}
          class="inline-flex cursor-pointer items-center gap-2 rounded-full border border-dark-secondary/50 px-6 py-3 font-semibold text-dark-secondary hover:bg-dark-primary/10 disabled:cursor-wait"
          onclick={() => session.loadMore()}
          >{#if session.loadingMore}{@render spinner()}{labels.loadingResults}{:else}{labels.loadMore}{/if}</button
        >
      </div>
    {:else}
      <p class="mt-7 text-center text-sm text-dark-text-muted">
        {dictionary.endOfResultsMessage()}
      </p>
    {/if}
  </section>
</AVariantShell>
