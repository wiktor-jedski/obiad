<script lang="ts">
  import { formatFoodQuantityValue, getDictionary } from "../../../../i18n";
  import { interfaceLanguage } from "../../../../interfaceLanguage";
  import { loadExample, type ExampleMeal } from "../../exampleState.svelte";
  import type { SearchSession } from "../../searchSession.svelte";
  import { prototypeLabels } from "../../labels";
  import PrototypeImage from "../../PrototypeImage.svelte";
  import BVariantShell, { searchField } from "./BVariantShell.svelte";

  let { search }: { search: SearchSession } = $props();
  const dictionary = $derived(getDictionary($interfaceLanguage));
  const labels = $derived(prototypeLabels($interfaceLanguage));
  let example = $state.raw(loadExample());
</script>

{#snippet plate(meal: ExampleMeal, label: string, right: boolean)}
  <figure class="min-w-0">
    <div
      class="mb-2 flex items-center gap-2 font-data text-[0.68rem] font-semibold tracking-[0.15em] uppercase text-[#923b28]"
    >
      <span>{label}</span><span
        aria-hidden="true"
        class="h-px flex-1 bg-current/45"
      ></span>
    </div>
    <div
      class="aspect-[4/3] overflow-hidden bg-[#e6dfd0] sm:aspect-auto sm:h-[clamp(13rem,24vw,22rem)] {right
        ? 'bg-[#dfd6c6]'
        : ''}"
    >
      <PrototypeImage
        imageKey={meal.imageKey}
        alt=""
        class="size-full object-cover"
      />
    </div>
    <figcaption class="pt-3 sm:pt-4">
      <p
        class="font-nutrition text-[1.4rem] leading-[1.04] tracking-[-0.035em] wrap-anywhere sm:text-4xl lg:text-5xl"
      >
        {meal.names[$interfaceLanguage]}
      </p>
      <p
        class="mt-2 flex flex-wrap gap-x-2 gap-y-1 font-data text-[0.68rem] text-[#61594c] sm:text-xs"
      >
        <span>{formatFoodQuantityValue(meal.quantity, $interfaceLanguage)}</span
        ><span aria-hidden="true">/</span><span
          >{Math.round(meal.calories)} kcal</span
        >
      </p>
    </figcaption>
  </figure>
{/snippet}

<BVariantShell active="home">
  <h1 class="sr-only">obiad — {dictionary.searchLabel()}</h1>
  <section
    class="grid items-end gap-5 pt-8 pb-9 sm:pt-12 sm:pb-14 lg:grid-cols-[minmax(0,1fr)_minmax(0,2.4fr)] lg:gap-16"
  >
    <p
      class="max-w-[25ch] font-nutrition text-xl leading-tight italic text-[#61594c] sm:text-2xl"
    >
      {labels.heroSubline}
    </p>
    {@render searchField(search, dictionary, $interfaceLanguage, true)}
  </section>
  <section
    aria-labelledby="paper-pair"
    class="border-t border-[#181711]/40 pt-4 sm:pt-6"
  >
    <h2
      id="paper-pair"
      class="mb-5 font-nutrition text-3xl leading-none tracking-tight italic sm:mb-7 sm:text-4xl"
    >
      {dictionary.foundSubstitutionsHeading()}
    </h2>
    {#await example}
      <div
        role="status"
        class="border-y border-[#181711]/15 py-10 font-nutrition text-2xl"
      >
        {labels.loadingResults}
      </div>
    {:then pair}
      {#if pair.original && pair.swap}
        <div
          class="grid grid-cols-[minmax(0,1fr)_auto_minmax(0,1fr)] items-start gap-2 sm:grid-cols-[minmax(0,5fr)_auto_minmax(0,7fr)] sm:gap-5"
        >
          {@render plate(pair.original, dictionary.beforeStep(), false)}
          <span
            aria-hidden="true"
            class="mt-[clamp(2.6rem,14vw,12rem)] font-nutrition text-2xl leading-none text-[#923b28] sm:text-5xl"
            >→</span
          >
          {@render plate(pair.swap, dictionary.stepResult(), true)}
        </div>
      {:else}
        <p role="status" class="font-nutrition text-xl">
          {dictionary.retryMessage()}
        </p>
        <button
          type="button"
          class="mt-3 cursor-pointer border-b border-current py-1 text-[#923b28]"
          onclick={() => (example = loadExample())}
          >{dictionary.retryButtonLabel()}</button
        >
      {/if}
    {/await}
  </section>
</BVariantShell>
