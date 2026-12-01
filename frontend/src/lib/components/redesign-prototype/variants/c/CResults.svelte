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
  import { currentVariantHref } from "../../variant";
  import PrototypeImage from "../../PrototypeImage.svelte";
  import PrototypeNumberInput from "../../PrototypeNumberInput.svelte";
  import CVariantShell, { commandPrompt } from "./CVariantShell.svelte";

  let { search }: { search: SearchSession } = $props();
  const dictionary = $derived(getDictionary($interfaceLanguage));
  const labels = $derived(prototypeLabels($interfaceLanguage));
  const number = $derived(
    new Intl.NumberFormat($interfaceLanguage, { maximumFractionDigits: 1 }),
  );
  const nutrients = ["protein", "carbohydrate", "fat"] as const;
</script>

{#snippet foodName(food: PrototypeSelected | PrototypeSubstitute)}
  {#if hasMealRecipe(food.foodObjectId, food.names)}
    <a
      href={currentVariantHref(`/meals/${food.foodObjectId}`)}
      class="underline decoration-[#ffb86c]/50 underline-offset-4 hover:text-[#ffb86c]"
      >{food.names[$interfaceLanguage]}</a
    >
  {:else}
    {food.names[$interfaceLanguage]}
  {/if}
{/snippet}

<CVariantShell active="results">
  <div
    class="grid items-start gap-y-7 lg:grid-cols-[minmax(15rem,0.28fr)_minmax(0,1fr)] lg:gap-x-6 xl:gap-x-8"
  >
    <aside class="min-w-0 lg:sticky lg:top-20">
      {@render commandPrompt(search, dictionary, $interfaceLanguage)}
      <section class="mt-3 border border-white/15 bg-[#101214]">
        <div
          class="flex items-center justify-between gap-2 border-b border-white/15 px-3 py-2.5 text-[10px] tracking-widest uppercase"
        >
          <h2>{dictionary.selectedFoodLabel()}</h2>
          {#if session.food}<span class="text-[#ffb86c]"
              >#{session.food.foodObjectId}</span
            >{/if}
        </div>
        {#if session.selected}
          {@const selected = session.selected}
          <div class="flex items-center gap-3 p-3 lg:flex-col lg:items-start">
            <div
              class="relative size-16 shrink-0 overflow-hidden bg-[#1a1d1e] lg:h-32 lg:w-full lg:bg-[radial-gradient(#52575a_0.7px,transparent_0.7px)] lg:[background-size:9px_9px]"
            >
              <PrototypeImage
                imageKey={selected.imageKey}
                alt=""
                class="absolute inset-0 size-full object-contain p-1.5"
              />
            </div>
            <h3
              class="text-lg leading-tight font-medium tracking-tight wrap-anywhere"
            >
              {@render foodName(selected)}
            </h3>
          </div>
          {#if session.availableUnits.length > 1}
            <div
              class="flex items-center justify-between gap-2 border-y border-white/10 px-3 py-2.5"
            >
              <span class="text-xs text-[#b3b7ba]"
                >{dictionary.unitLabel()}</span
              >
              <div
                role="group"
                aria-label={dictionary.unitLabel()}
                class="flex divide-x divide-white/20 border border-white/25"
              >
                {#each session.availableUnits as option (option.unit)}
                  <button
                    type="button"
                    aria-pressed={option.unit === session.displayUnit}
                    onclick={() => session.switchUnit(option.unit)}
                    class="cursor-pointer px-2 py-1 text-[11px] text-[#cccfd0] hover:text-white aria-pressed:bg-[#ffb86c] aria-pressed:text-[#101214]"
                    >{option.unit === "serving"
                      ? dictionary.servingUnit()
                      : option.unit}</button
                  >
                {/each}
              </div>
            </div>
          {/if}
          <dl class="px-3">
            {#each session.fields as field (field.field)}
              {@const label = nutritionFieldLabel(
                field.field,
                $interfaceLanguage,
              )}
              <div
                class="flex min-h-9 items-center justify-between gap-2 border-b border-white/10 text-xs last:border-0"
              >
                <dt class="text-[#b3b7ba]">{label}</dt>
                <dd class="flex items-baseline gap-1.5 text-[#ffb86c]">
                  <PrototypeNumberInput
                    {...field}
                    {label}
                    oncommit={(value) => session.commit(field.field, value)}
                    onerror={(error) => (session.editorError = error)}
                  />
                  <span class="text-[10px] text-[#b3b7ba]"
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
          {#if session.editorError}<p
              role="alert"
              class="border-t border-[#ffb86c]/40 px-3 py-2 text-xs text-[#ffb86c]"
            >
              {session.message($interfaceLanguage)}
            </p>{/if}
        {:else}
          <p class="p-3 text-xs text-[#b3b7ba]">
            {session.food?.names[$interfaceLanguage] ??
              (session.status === "loading"
                ? dictionary.loadingNutritionValues()
                : dictionary.searchPlaceholder())}
          </p>
        {/if}
      </section>
    </aside>
    <section class="min-w-0">
      <header
        class="flex min-h-12 flex-wrap items-baseline justify-between gap-2 border-b border-white/20 pb-3"
      >
        <h1
          class="text-3xl leading-tight font-medium tracking-[-0.075em] sm:text-4xl"
        >
          {dictionary.foundSubstitutionsHeading()}
        </h1>
        <span class="text-xs text-[#adb1b4]"
          >[<span class="text-[#ffb86c]">{session.substitutes.length}</span> / {session.totalCount}]</span
        >
      </header>
      {#if session.substitutes.length}
        <div
          role="region"
          aria-label={dictionary.foundSubstitutionsHeading()}
          class="overflow-x-auto overscroll-x-contain"
        >
          <table
            class="w-full min-w-[17rem] border-collapse text-right text-xs sm:min-w-[42rem]"
          >
            <thead class="bg-[#151718] text-[10px] text-[#b9bdbf]">
              <tr
                class="h-9 border-b border-white/15 [&>th]:px-2 [&>th]:font-medium"
              >
                <th scope="col" class="w-9 text-left">#</th><th
                  scope="col"
                  class="text-left">{dictionary.foodsHeading()}</th
                >
                <th scope="col" class="hidden sm:table-cell"
                  >{dictionary.similarityLabel()}</th
                ><th scope="col">{dictionary.quantityLabel()}</th><th
                  scope="col"
                  ><abbr title={dictionary.caloriesLabel()} class="no-underline"
                    >kcal</abbr
                  ></th
                >
                {#each nutrients as nutrient (nutrient)}
                  {@const name = nutritionFieldLabel(
                    nutrient,
                    $interfaceLanguage,
                  )}
                  <th scope="col" class="hidden md:table-cell"
                    ><abbr title={`${name} (g)`} class="no-underline"
                      >{name[0]}
                      <span class="font-normal text-[#9ea4a7]">(g)</span></abbr
                    ></th
                  >
                {/each}
              </tr>
            </thead>
            <tbody>
              {#each session.substitutes as food, index (food.foodObjectId)}
                <tr
                  class="h-9 border-b border-white/10 focus-within:bg-[#ffb86c]/8 hover:bg-[#ffb86c]/8 [&>td]:px-2 [&>td]:py-1.5"
                >
                  <td class="text-left text-[10px] text-[#a2a7aa]"
                    >{String(index + 1).padStart(2, "0")}</td
                  >
                  <th
                    scope="row"
                    class="min-w-28 px-2 py-1.5 text-left font-medium"
                    >{@render foodName(food)}</th
                  >
                  <td class="hidden whitespace-nowrap sm:table-cell"
                    ><span class="inline-flex items-center gap-2"
                      ><span
                        aria-hidden="true"
                        class="h-[3px] w-8 bg-white/15 xl:w-12"
                        ><span
                          class="block h-full bg-[#ffb86c]"
                          style:width={`${food.similarityPercent}%`}
                        ></span></span
                      ><span class="min-w-[4ch] text-[#ffb86c]"
                        >{number.format(food.similarityPercent)}%</span
                      ></span
                    ></td
                  >
                  <td class="whitespace-nowrap"
                    >{formatFoodQuantityValue(
                      food.portion,
                      $interfaceLanguage,
                    )}</td
                  ><td>{number.format(food.calories)}</td>
                  {#each nutrients as nutrient (nutrient)}<td
                      class="hidden text-[#c3c6c8] md:table-cell"
                      >{number.format(food.macros[nutrient])}</td
                    >{/each}
                </tr>
              {/each}
            </tbody>
          </table>
        </div>
      {/if}
      {#if session.status === "error"}
        <div
          class="flex flex-wrap items-center justify-between gap-4 border-b border-white/15 py-4 text-xs"
        >
          <p role="alert">{dictionary.retryMessage()}</p>
          <button
            class="cursor-pointer border border-[#ffb86c]/60 px-3 py-2 text-[#ffb86c]"
            onclick={() => session.retry()}
            >{dictionary.retryButtonLabel()}</button
          >
        </div>
      {:else if session.status === "idle"}
        <p class="py-8 text-sm text-[#adb1b4]">
          ❯ {dictionary.searchPlaceholder()}
        </p>
      {:else if session.status === "empty"}
        <p role="status" class="py-8 text-sm text-[#adb1b4]">
          {dictionary.zeroResultsMessage()}
        </p>
      {:else if session.status === "loading" || session.loadingMore}
        <p
          role="status"
          class="flex items-center gap-3 py-6 text-xs text-[#adb1b4]"
        >
          <span class="h-1 w-6 bg-[#ffb86c] motion-safe:animate-pulse"
          ></span>{labels.loadingResults}
        </p>
      {:else if session.hasMore}
        <button
          type="button"
          onclick={() => session.loadMore()}
          class="mt-3 cursor-pointer border border-white/25 px-4 py-2 text-xs hover:border-[#ffb86c] hover:text-[#ffb86c]"
          ><span class="text-[#ffb86c]">+</span> {labels.loadMore}</button
        >
      {:else}
        <p role="status" class="py-4 text-xs text-[#adb1b4]">
          {dictionary.endOfResultsMessage()}
        </p>
      {/if}
    </section>
  </div>
</CVariantShell>
