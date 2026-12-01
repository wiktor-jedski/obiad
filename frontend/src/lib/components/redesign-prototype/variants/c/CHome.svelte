<script lang="ts">
  import { formatFoodQuantityValue, getDictionary } from "../../../../i18n";
  import { interfaceLanguage } from "../../../../interfaceLanguage";
  import { nutritionFieldLabel } from "../../../../nutritionEditing";
  import type { SearchSession } from "../../searchSession.svelte";
  import { loadExample } from "../../exampleState.svelte";
  import { prototypeLabels } from "../../labels";
  import PrototypeImage from "../../PrototypeImage.svelte";
  import CVariantShell, { commandPrompt } from "./CVariantShell.svelte";

  let { search }: { search: SearchSession } = $props();
  const dictionary = $derived(getDictionary($interfaceLanguage));
  const number = $derived(
    new Intl.NumberFormat($interfaceLanguage, { maximumFractionDigits: 1 }),
  );
  const nutrients = ["protein", "carbohydrate", "fat"] as const;
  let example = $state.raw(loadExample());
</script>

<CVariantShell active="home">
  <div
    class="grid border-y border-white/15 lg:grid-cols-[minmax(0,0.84fr)_minmax(0,1.16fr)]"
  >
    <section
      class="flex min-w-0 flex-col pb-7 lg:border-r lg:border-white/15 lg:pr-9 lg:pb-0"
    >
      <h1
        class="mt-6 mb-5 text-[clamp(2.4rem,5.7vw,5.8rem)] leading-none font-medium tracking-[-0.09em] sm:mt-9 lg:mt-12"
      >
        {dictionary.searchLabel()}<span
          aria-hidden="true"
          class="ml-1 inline-block h-[0.12em] w-[0.42em] bg-[#ffb86c]"
        ></span>
      </h1>
      <p class="mb-5 text-sm leading-relaxed text-[#b3b7ba]">
        {prototypeLabels($interfaceLanguage).heroSubline}
      </p>
      {@render commandPrompt(search, dictionary, $interfaceLanguage)}
      <div
        class="mt-3 flex flex-wrap items-center justify-between gap-2 text-[10px] tracking-wide text-[#a2a7aa]"
      >
        <span
          ><kbd class="text-[#ffb86c]">↑ ↓</kbd>
          {dictionary.suggestionsListLabel()}</span
        >
        <span
          ><kbd class="text-[#ffb86c]">↵</kbd> {dictionary.searchLabel()}</span
        >
      </div>
      <div aria-hidden="true" class="mt-auto hidden pt-10 pb-8 lg:block">
        <svg viewBox="0 0 500 170" class="w-full text-[#a2a7aa]" fill="none">
          <defs
            ><pattern
              id="c-dots"
              width="10"
              height="10"
              patternUnits="userSpaceOnUse"
              ><circle cx="5" cy="5" r=".65" fill="#62686d" /></pattern
            ></defs
          >
          <rect x="0" y="0" width="500" height="170" fill="url(#c-dots)" />
          <g stroke="#6e7275" stroke-width="1"
            ><path d="M8 16V8h8m468 0h8v8M8 154v8h8m468 0h8v-8" /><path
              d="M75 26v102m350-102v102M32 126h436"
              stroke-dasharray="3 5"
            /></g
          >
          <g stroke="#ffb86c" stroke-width="1.7"
            ><path d="M28 80q47 65 94 0zM378 80q47 65 94 0z" /><path
              d="M75 115h350M250 112l-21 25h42z"
            /><path d="M35 74h80m270 0h80" stroke-dasharray="2 4" /></g
          >
          <text
            x="250"
            y="79"
            fill="#ffb86c"
            text-anchor="middle"
            font-size="24">=</text
          >
          <g fill="#a2a7aa" text-anchor="middle" font-size="10"
            ><text x="75" y="151">01</text><text x="250" y="154">kcal</text
            ><text x="425" y="151">02</text></g
          >
        </svg>
      </div>
    </section>
    <section
      class="min-w-0 border-t border-white/15 bg-[#101214] lg:border-t-0"
      aria-label={dictionary.nutritionHeading()}
    >
      <div
        class="flex items-center justify-between gap-4 border-b border-white/15 px-3 py-3 sm:px-5"
      >
        <h2 class="text-xs font-medium tracking-[0.16em] uppercase">
          {dictionary.nutritionHeading()}
        </h2>
        <span aria-hidden="true" class="text-sm text-[#ffb86c]">01 ⇄ 02</span>
      </div>
      {#await example}
        <div
          role="status"
          class="grid min-h-56 content-center justify-center gap-3 p-4 text-center text-xs text-[#b6b9bc]"
        >
          <span class="mx-auto h-1 w-12 bg-[#ffb86c] motion-safe:animate-pulse"
          ></span>{dictionary.loadingNutritionValues()}
        </div>
      {:then pair}
        {#if pair.original && pair.swap}
          {@const meals = [pair.original, pair.swap]}
          <div class="grid grid-cols-2 divide-x divide-white/15">
            {#each meals as meal, index (index)}
              <figure class="min-w-0">
                <div
                  class="relative isolate flex h-32 items-center justify-center overflow-hidden bg-[#1a1d1e] bg-[radial-gradient(#555a5d_0.7px,transparent_0.7px)] [background-size:9px_9px] sm:h-48 xl:h-56"
                >
                  <PrototypeImage
                    imageKey={meal.imageKey}
                    alt=""
                    class="h-full w-full object-contain p-3 drop-shadow-sm"
                  />
                  <span
                    aria-hidden="true"
                    class="pointer-events-none absolute inset-3 border-white/30 before:absolute before:top-0 before:left-0 before:size-3 before:border-t before:border-l before:border-inherit after:absolute after:right-0 after:bottom-0 after:size-3 after:border-r after:border-b after:border-inherit"
                  ></span>
                </div>
                <figcaption class="px-3 py-3 sm:px-5 sm:py-4">
                  <span
                    class="block text-[10px] leading-4 tracking-widest text-[#acb0b3] uppercase"
                    ><span class="text-[#ffb86c]">0{index + 1}</span> / {index ===
                    0
                      ? dictionary.selectedFoodLabel()
                      : dictionary.foundSubstitutionsHeading()}</span
                  >
                  <h3
                    class="mt-1 text-[15px] leading-snug font-semibold wrap-anywhere sm:text-lg"
                  >
                    {meal.names[$interfaceLanguage]}
                  </h3>
                  <p class="mt-2 text-xs text-[#b6b9bc]">
                    {formatFoodQuantityValue(meal.quantity, $interfaceLanguage)}
                  </p>
                </figcaption>
              </figure>
            {/each}
          </div>
          <table class="w-full table-fixed border-t border-white/15 text-xs">
            <caption class="sr-only">{dictionary.nutritionHeading()}</caption>
            <thead class="text-[10px] font-normal text-[#a2a7aa]"
              ><tr
                ><td></td>{#each meals as meal, i (i)}<th
                    class="px-3 pt-2 text-right font-normal sm:px-5"
                    scope="col"
                    ><span aria-hidden="true">0{i + 1}</span><span
                      class="sr-only">{meal.names[$interfaceLanguage]}</span
                    ></th
                  >{/each}</tr
              ></thead
            >
            <tbody
              ><tr class="text-[#ffb86c]"
                ><th
                  scope="row"
                  class="px-3 py-2 text-left text-xs font-medium sm:px-5"
                  >{dictionary.caloriesLabel()}</th
                >{#each meals as meal, i (i)}<td
                    class="px-3 py-2 text-right sm:px-5"
                    >{number.format(meal.calories)} kcal</td
                  >{/each}</tr
              >
              {#each nutrients as nutrient (nutrient)}
                <tr class="border-t border-white/10"
                  ><th
                    scope="row"
                    class="px-3 py-2 text-left text-[11px] font-normal wrap-anywhere text-[#b6b9bc] sm:px-5"
                    >{nutritionFieldLabel(nutrient, $interfaceLanguage)}</th
                  >{#each meals as meal, i (i)}<td
                      class="px-3 py-2 text-right sm:px-5"
                      >{number.format(meal.macros[nutrient])} g</td
                    >{/each}</tr
                >
              {/each}
            </tbody>
          </table>
        {:else}
          <div
            class="grid min-h-48 place-content-center justify-items-start gap-4 p-5 text-sm"
          >
            <p role="status">{dictionary.retryMessage()}</p>
            <button
              class="cursor-pointer border border-[#ffb86c]/60 px-3 py-2 text-[#ffb86c]"
              onclick={() => (example = loadExample())}
              >{dictionary.retryButtonLabel()}</button
            >
          </div>
        {/if}
      {/await}
    </section>
  </div>
</CVariantShell>
