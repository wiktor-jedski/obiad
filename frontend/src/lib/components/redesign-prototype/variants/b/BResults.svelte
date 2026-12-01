<script lang="ts">
  import { formatFoodQuantityValue, getDictionary } from "../../../../i18n";
  import { interfaceLanguage } from "../../../../interfaceLanguage";
  import { nutritionFieldLabel } from "../../../../nutritionEditing";
  import { hasMealRecipe } from "../../../../recipes";
  import {
    prototypeSession as session,
    type PrototypeSelected,
    type PrototypeSubstitute,
  } from "../../prototypeState.svelte";
  import type { SearchSession } from "../../searchSession.svelte";
  import { prototypeLabels } from "../../labels";
  import PrototypeImage from "../../PrototypeImage.svelte";
  import PrototypeNumberInput from "../../PrototypeNumberInput.svelte";
  import { currentVariantHref } from "../../variant";
  import BVariantShell, { searchField } from "./BVariantShell.svelte";

  let { search }: { search: SearchSession } = $props();
  const dictionary = $derived(getDictionary($interfaceLanguage));
  const labels = $derived(prototypeLabels($interfaceLanguage));
  const nutrients = ["calories", "protein", "carbohydrate", "fat"] as const;
  const selected = $derived(session.selected);
  const error = $derived(session.message($interfaceLanguage));
  const number = $derived(
    new Intl.NumberFormat($interfaceLanguage, { maximumFractionDigits: 1 }),
  );
</script>

{#snippet foodName(food: PrototypeSelected | PrototypeSubstitute)}
  {#if hasMealRecipe(food.foodObjectId, food.names)}
    <a
      class="underline decoration-[#923b28]/55 decoration-1 underline-offset-[0.14em] hover:text-[#923b28]"
      href={currentVariantHref(`/meals/${food.foodObjectId}`)}
      >{food.names[$interfaceLanguage]}</a
    >
  {:else}
    {food.names[$interfaceLanguage]}
  {/if}
{/snippet}

<BVariantShell active="results">
  <div class="mt-6 mb-8 sm:my-10 sm:ml-auto sm:max-w-[38rem]">
    {@render searchField(search, dictionary, $interfaceLanguage, false)}
  </div>
  {#if selected}
    <article
      aria-labelledby="paper-selected"
      class="border-t border-current pt-3 sm:pt-4"
    >
      <p
        class="font-data text-[0.7rem] font-semibold tracking-[0.15em] uppercase text-[#923b28]"
      >
        {dictionary.selectedFoodLabel()}
      </p>
      <h1
        id="paper-selected"
        class="mt-3 mb-5 max-w-[22ch] font-nutrition text-5xl leading-[0.96] tracking-[-0.055em] wrap-anywhere sm:mb-8 sm:text-7xl"
      >
        {@render foodName(selected)}
      </h1>
      <div
        class="grid gap-6 lg:grid-cols-[minmax(0,7fr)_minmax(0,5fr)] lg:items-start lg:gap-10"
      >
        <PrototypeImage
          imageKey={selected.imageKey}
          alt=""
          class="aspect-[3/2] w-full bg-[#e6dfd0] object-cover"
        />
        <div class="min-w-0 border-t-[3px] border-current pt-2">
          <h2 class="mb-4 font-nutrition text-3xl tracking-tight sm:text-4xl">
            {dictionary.nutritionHeading()}
          </h2>
          {#if session.availableUnits.length > 1}
            <div
              role="group"
              aria-label={dictionary.unitLabel()}
              class="mb-3 inline-flex border border-[#181711]/40 font-data text-xs"
            >
              {#each session.availableUnits as option (option.unit)}
                <button
                  type="button"
                  class="cursor-pointer px-3 py-1.5 hover:underline aria-pressed:bg-[#181711] aria-pressed:text-[#f4f1e8]"
                  aria-pressed={session.displayUnit === option.unit}
                  onclick={() => session.switchUnit(option.unit)}
                  >{option.unit === "serving"
                    ? dictionary.servingUnit()
                    : option.unit}</button
                >
              {/each}
            </div>
          {/if}
          <dl>
            {#each session.fields as field (field.field)}
              {@const label = nutritionFieldLabel(
                field.field,
                $interfaceLanguage,
              )}
              <div
                class="flex flex-wrap items-baseline justify-between gap-x-3 border-t border-[#181711]/25 py-1.5"
              >
                <dt class="font-ui text-sm">{label}</dt>
                <dd
                  class="flex min-w-0 items-baseline gap-1 font-nutrition text-3xl leading-tight tabular-nums text-[#923b28]"
                >
                  <PrototypeNumberInput
                    {...field}
                    {label}
                    oncommit={(value) => session.commit(field.field, value)}
                    onerror={(reason) => (session.editorError = reason)}
                  />
                  <span class="font-data text-xs text-[#61594c]"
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
          {#if error}<p role="alert" class="mt-2 text-sm text-[#923b28]">
              {error}
            </p>{/if}
        </div>
      </div>
    </article>
  {/if}

  <section
    class="mt-8 border-t-[3px] border-current pt-4 sm:mt-14"
    aria-labelledby="paper-substitutes"
    aria-busy={session.status === "loading" || session.loadingMore}
  >
    <div class="mb-6 flex items-baseline justify-between gap-2">
      <h2
        id="paper-substitutes"
        class="font-nutrition text-4xl leading-none tracking-[-0.045em] sm:text-6xl"
      >
        {dictionary.foundSubstitutionsHeading()}
      </h2>
      {#if selected}<span
          class="font-nutrition text-3xl italic text-[#923b28] sm:text-5xl"
          >{number.format(session.totalCount)}</span
        >{/if}
    </div>
    {#if session.substitutes.length}
      <ol class="grid gap-y-7 sm:grid-cols-12 sm:gap-x-8 sm:gap-y-12">
        {#each session.substitutes as food, index (food.foodObjectId)}
          <li
            class="min-w-0 {index % 4 === 0 || index % 4 === 3
              ? 'sm:col-span-7'
              : 'sm:col-span-5'}"
          >
            <article class="border-t border-[#181711]/40 pt-2">
              <div
                class="mb-2 flex items-baseline justify-between gap-2 font-data text-xs text-[#61594c]"
              >
                <span aria-hidden="true"
                  >№ {String(index + 1).padStart(2, "0")}</span
                ><span
                  >{formatFoodQuantityValue(
                    food.portion,
                    $interfaceLanguage,
                  )}</span
                >
              </div>
              <PrototypeImage
                imageKey={food.imageKey}
                alt=""
                class="h-auto w-full bg-[#e6dfd0] object-cover max-sm:aspect-[16/10] sm:h-[clamp(12rem,23vw,21rem)]"
              />
              <div
                class="mt-3 flex flex-wrap items-start justify-between gap-x-4 gap-y-2"
              >
                <h3
                  class="min-w-[min(100%,9rem)] flex-1 font-nutrition text-3xl leading-[1.05] tracking-[-0.035em] wrap-anywhere sm:text-4xl"
                >
                  {@render foodName(food)}
                </h3>
                <p class="text-right text-[#923b28]">
                  <span
                    class="block font-nutrition text-4xl leading-none tracking-[-0.055em] sm:text-5xl"
                    >{number.format(food.similarityPercent)}<small
                      class="text-[0.6em]">%</small
                    ></span
                  ><span
                    class="font-data text-[0.6rem] tracking-wider uppercase"
                    >{dictionary.similarityLabel()}</span
                  >
                </p>
              </div>
              <dl
                class="mt-4 grid grid-cols-2 gap-x-3 gap-y-2 border-t border-[#181711]/20 pt-2 lg:grid-cols-4"
              >
                {#each nutrients as field (field)}
                  <div>
                    <dt class="text-xs text-[#61594c]">
                      {nutritionFieldLabel(field, $interfaceLanguage)}
                    </dt>
                    <dd class="font-data text-xs">
                      {number.format(
                        field === "calories"
                          ? food.calories
                          : food.macros[field],
                      )}
                      {field === "calories" ? "kcal" : "g"}
                    </dd>
                  </div>
                {/each}
              </dl>
            </article>
          </li>
        {/each}
      </ol>
    {/if}
    <div
      class="mt-6 border-y border-[#181711]/30 py-4 font-nutrition text-lg sm:mt-10"
    >
      {#if session.status === "idle"}
        <label for="paper-search" class="cursor-text"
          >{dictionary.searchPlaceholder()}</label
        >
      {:else if session.status === "loading"}
        <p role="status">{labels.loadingResults}</p>
      {:else if session.status === "error"}
        <p role="alert">{dictionary.retryMessage()}</p>
        <button
          class="mt-2 cursor-pointer text-[#923b28] underline"
          onclick={() => session.retry()}
          >{dictionary.retryButtonLabel()}</button
        >
      {:else if session.status === "empty" && !session.substitutes.length}
        <p role="status">{dictionary.zeroResultsMessage()}</p>
      {:else if session.hasMore}
        <button
          type="button"
          disabled={session.loadingMore}
          class="flex w-full cursor-pointer items-center justify-between gap-3 text-left font-nutrition text-2xl text-[#923b28] enabled:hover:underline disabled:opacity-70"
          onclick={() => session.loadMore()}
          ><span
            >{session.loadingMore
              ? labels.loadingResults
              : labels.loadMore}</span
          ><span aria-hidden="true">↓</span></button
        >
      {:else}
        <p role="status" class="text-[#61594c]">
          {dictionary.endOfResultsMessage()}
        </p>
      {/if}
    </div>
  </section>
</BVariantShell>
