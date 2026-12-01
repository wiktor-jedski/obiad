<script module lang="ts">
  import { tick } from "svelte";
  import {
    formatFoodQuantityValue,
    formatMacronutrientValue,
    getDictionary,
    type InterfaceLanguage,
  } from "../../../../i18n";
  import type { SearchSession } from "../../searchSession.svelte";
  import { prototypeLabels } from "../../labels";

  /** The search control on the search and results pages. */
  export { searchField };
</script>

<script lang="ts">
  import { interfaceLanguage } from "../../../../interfaceLanguage";
  import { loadExample, type ExampleMeal } from "../../exampleState.svelte";
  import PrototypeImage from "../../PrototypeImage.svelte";
  import AVariantShell from "./AVariantShell.svelte";

  let { search }: { search: SearchSession } = $props();
  const dictionary = $derived(getDictionary($interfaceLanguage));
  const labels = $derived(prototypeLabels($interfaceLanguage));
  let example = $state.raw(loadExample());
</script>

{#snippet searchField(session: SearchSession, language: InterfaceLanguage)}
  {@const d = getDictionary(language)}
  <div class="relative w-full">
    <div
      class="flex h-14 items-center gap-3 rounded-full border border-[#667968] bg-[#19221b] px-5 shadow-sm focus-within:border-dark-primary focus-within:ring-2 focus-within:ring-dark-primary/65 sm:h-16 sm:px-6"
    >
      <svg
        aria-hidden="true"
        viewBox="0 0 24 24"
        fill="none"
        stroke="currentColor"
        stroke-width="1.7"
        class="size-5 shrink-0 text-dark-secondary"
        ><circle cx="10.5" cy="10.5" r="6.75" /><path
          d="m16 16 5 5"
          stroke-linecap="round"
        /></svg
      >
      <input
        type="text"
        autocomplete="off"
        role="combobox"
        aria-autocomplete="list"
        aria-label={d.searchLabel()}
        aria-controls={session.listboxId}
        aria-expanded={session.open}
        aria-activedescendant={session.activeOptionId}
        placeholder={d.searchPlaceholder()}
        value={session.query}
        oninput={session.onInput}
        onfocus={session.onFocus}
        onblur={session.onBlur}
        onkeydown={async (event) => {
          session.onKeydown(event);
          if (event.key === "ArrowUp" || event.key === "ArrowDown") {
            await tick();
            if (session.activeOptionId)
              document
                .getElementById(session.activeOptionId)
                ?.scrollIntoView({ block: "nearest" });
          }
        }}
        class="h-full min-w-0 flex-1 bg-transparent text-base text-white placeholder:text-[#b5c3b6] focus-visible:outline-none! sm:text-lg"
      />
    </div>
    <div
      hidden={!session.open}
      class="absolute inset-x-0 top-full z-30 mt-2 overflow-hidden rounded-3xl border border-[#465a47] bg-dark-surface shadow-2xl"
    >
      <ul
        role="listbox"
        id={session.listboxId}
        aria-label={d.suggestionsListLabel()}
        class="max-h-64 overflow-y-auto p-1.5"
      >
        {#each session.items as item, index (item.foodObjectId)}
          <li
            role="option"
            id={session.optionId(item)}
            aria-selected={session.activeIndex === index}
          >
            <button
              type="button"
              tabindex="-1"
              onmousedown={(event) => event.preventDefault()}
              onclick={() => session.select(item)}
              class="block w-full cursor-pointer rounded-2xl px-4 py-2.5 text-left hover:bg-dark-primary/15 {session.activeIndex ===
              index
                ? 'bg-[#2a4030] text-dark-secondary'
                : ''}">{item.names[language]}</button
            >
          </li>
        {/each}
      </ul>
      {#if session.open && !session.items.length}<p
          role="status"
          class="px-5 pb-4 text-sm text-dark-text-muted"
        >
          {prototypeLabels(language).noSuggestions}
        </p>{/if}
    </div>
  </div>
{/snippet}

{#snippet exampleCard(meal: ExampleMeal, label: string, swap: boolean)}
  <article
    class="min-w-0 rounded-[26px] border p-5 sm:p-6 {swap
      ? 'border-[#385840] bg-[#16251a]'
      : 'border-[#324036] bg-dark-surface'}"
  >
    <p
      class="flex items-center gap-2 text-sm font-medium {swap
        ? 'text-dark-secondary'
        : 'text-[#c2cbbf]'}"
    >
      <span
        aria-hidden="true"
        class="size-2 rounded-full {swap
          ? 'bg-dark-primary'
          : 'border border-current'}"
      ></span>{label}
    </p>
    <div class="mt-5 flex items-center gap-4">
      <PrototypeImage
        imageKey={meal.imageKey}
        alt=""
        class="size-16 shrink-0 rounded-2xl bg-[#253129] object-cover sm:size-20"
      />
      <div class="min-w-0">
        <h3
          class="text-xl leading-tight font-semibold tracking-tight wrap-anywhere sm:text-2xl"
        >
          {meal.names[$interfaceLanguage]}
        </h3>
        <p class="mt-1 text-sm text-dark-text-muted">
          {formatFoodQuantityValue(meal.quantity, $interfaceLanguage)}
        </p>
      </div>
    </div>
    <dl
      class="mt-5 grid grid-cols-2 gap-3 border-t border-white/10 pt-4 sm:grid-cols-4"
    >
      {#each [[dictionary.caloriesLabel(), `${meal.calories} kcal`], [dictionary.proteinLabel(), formatMacronutrientValue(meal.macros.protein, $interfaceLanguage)], [dictionary.carbohydratesLabel(), formatMacronutrientValue(meal.macros.carbohydrate, $interfaceLanguage)], [dictionary.fatLabel(), formatMacronutrientValue(meal.macros.fat, $interfaceLanguage)]] as [title, value] (title)}
        <div>
          <dt class="text-xs text-[#b2bdb2]">{title}</dt>
          <dd class="mt-0.5 font-nutrition text-xl">{value}</dd>
        </div>
      {/each}
    </dl>
  </article>
{/snippet}

<svelte:head><title>{dictionary.searchLabel()} · obiad</title></svelte:head>

<AVariantShell active="home">
  <section
    class="relative grid items-center gap-2 border-b border-[#314032] py-8 sm:grid-cols-[1.4fr_1fr] sm:gap-6 sm:py-20 lg:min-h-[30rem] lg:py-24"
  >
    <div class="relative z-10 min-w-0">
      <h1
        class="max-w-[13ch] text-[clamp(3.2rem,6.1vw,5.75rem)] leading-[0.98] font-semibold tracking-[-0.067em] text-balance"
      >
        {labels.heroHeadline}
      </h1>
      <p
        class="mt-4 max-w-md text-base leading-relaxed text-[#b8c5b8] sm:text-lg"
      >
        {labels.heroSubline}
      </p>
      <div class="mt-6 sm:mt-9">
        {@render searchField(search, $interfaceLanguage)}
      </div>
    </div>
    <svg
      aria-hidden="true"
      viewBox="0 0 390 260"
      class="pointer-events-none row-start-1 ml-auto h-32 w-auto max-w-full sm:col-start-2 sm:h-auto sm:w-full"
      fill="none"
    >
      <defs>
        <pattern
          id="a-plate-lines"
          width="5"
          height="5"
          patternUnits="userSpaceOnUse"
          patternTransform="rotate(40)"
          ><path d="M0 0v5" stroke="#637665" stroke-width="1" /></pattern
        >
        <g id="a-basil"
          ><path
            d="M0 0C-22-17-23-43-13-61 7-48 21-18 0 0Z"
            fill="#80995c"
            stroke="#233720"
            stroke-width="2"
          /><g stroke="#384d2d" stroke-width="1.4"
            ><path
              d="M0 0Q-1-31-13-61M-2-9-13-19m10-1 8-12m-10 4-10-10m7-1 5-10"
            /></g
          ></g
        >
        <g id="a-tomato-cell"
          ><path
            d="M6-9Q13-19 9-30T13-50Q28-63 45-47T47-28Q40-19 24-16T6-9Z"
            fill="#9b4435"
            stroke="#e9a47c"
            stroke-width="2"
          /><g fill="#f2bf87"
            ><ellipse
              cx="20"
              cy="-39"
              rx="2.1"
              ry="4"
              transform="rotate(-8 20 -39)"
            /><ellipse
              cx="31"
              cy="-38"
              rx="2.1"
              ry="4.2"
              transform="rotate(32 31 -38)"
            /><ellipse
              cx="37"
              cy="-31"
              rx="2.1"
              ry="4"
              transform="rotate(52 37 -31)"
            /><ellipse cx="18" cy="-28" rx="1.8" ry="3.5" /></g
          ></g
        >
      </defs>
      <g transform="rotate(-11 195 132)"
        ><ellipse
          cx="195"
          cy="137"
          rx="184"
          ry="112"
          fill="#17231b"
          stroke="#4a5d49"
          stroke-width="1.5"
        /><ellipse
          cx="195"
          cy="137"
          rx="174"
          ry="103"
          stroke="#84957b"
          stroke-width=".8"
        /><ellipse
          cx="195"
          cy="137"
          rx="152"
          ry="88"
          fill="url(#a-plate-lines)"
          opacity=".55"
        /><ellipse
          cx="195"
          cy="133"
          rx="149"
          ry="85"
          fill="#202e24"
          stroke="#53674f"
        /></g
      >
      <g transform="translate(205 99) rotate(24)"
        ><path d="M-6 10Q19-29 46-53" stroke="#98a768" stroke-width="4" /><use
          href="#a-basil"
          transform="translate(7 -7) rotate(-35)"
        /><use
          href="#a-basil"
          transform="translate(15 -21) rotate(72) scale(.83)"
        /><use
          href="#a-basil"
          transform="translate(29 -35) rotate(9) scale(.78)"
        /></g
      >
      <path
        d="M78 141c-7-21 7-44 24-52 11-13 31-20 50-16 21-4 49 14 53 34 9 23-5 49-25 64-12 11-23 13-38 15-24 2-51-13-64-45Z"
        fill="#bd634a"
        stroke="#e9a078"
        stroke-width="2"
      />
      <g stroke="#914734" stroke-width="1.3"
        ><path
          d="M105 102q-36 33-4 66m12-67q-25 40 4 73m8-72q-13 44 14 72m-3-73q11 13 13 32"
        /></g
      >
      <path
        d="m126 99-26-8 21-2-6-14 15 11q6-12 13-22l-5 23 22-4-16 12 16 8-23-3-7 14-1-14-17 10Z"
        fill="#546d40"
        stroke="#263e2b"
        stroke-width="1.5"
      />
      <g transform="translate(205 151) rotate(17) scale(1.02 .81)"
        ><path
          d="M-73 1C-76-42-43-73 0-73 40-76 75-45 75 0c1 43-34 74-73 75-39 1-71-25-75-74Z"
          fill="#a54934"
          stroke="#e58a67"
          stroke-width="2.5"
        /><path
          d="M-71-3c-1-40 29-65 68-66 44-1 73 26 74 66 0 35-33 66-71 66-40 0-71-29-71-66Z"
          fill="#d78161"
          stroke="#f1b18a"
          stroke-width="3"
        /><use href="#a-tomato-cell" /><use
          href="#a-tomato-cell"
          transform="rotate(72)"
        /><use href="#a-tomato-cell" transform="rotate(144)" /><use
          href="#a-tomato-cell"
          transform="rotate(216)"
        /><use href="#a-tomato-cell" transform="rotate(288)" /><path
          d="m-11-3 9-7 10 5 1 11-11 4-8-7Z"
          fill="#edb48a"
        /></g
      >
      <g fill="#91a479"
        ><ellipse
          cx="279"
          cy="170"
          rx="3"
          ry="1.4"
          transform="rotate(-33 279 170)"
        /><circle cx="291" cy="156" r="1.5" /><circle
          cx="286"
          cy="163"
          r="1"
        /><circle cx="116" cy="199" r="2" /><circle
          cx="125"
          cy="203"
          r="1.5"
        /></g
      >
    </svg>
  </section>
  <section class="py-8 sm:py-12" aria-labelledby="a-example-heading">
    <h2
      id="a-example-heading"
      class="mb-5 text-3xl font-semibold tracking-[-0.055em] sm:text-4xl"
    >
      {dictionary.foundSubstitutionsHeading()}
    </h2>
    {#await example}
      <p
        role="status"
        class="flex items-center gap-3 py-8 text-dark-text-muted"
      >
        <span
          class="size-4 rounded-full border-2 border-dark-primary border-r-transparent motion-safe:animate-spin"
        ></span>{dictionary.loadingNutritionValues()}
      </p>
    {:then pair}
      {#if pair.original && pair.swap}
        <div class="relative grid gap-3 lg:grid-cols-2 lg:gap-6">
          {@render exampleCard(
            pair.original,
            dictionary.selectedFoodLabel(),
            false,
          )}{@render exampleCard(
            pair.swap,
            dictionary.suggestionsListLabel(),
            true,
          )}<span
            aria-hidden="true"
            class="pointer-events-none absolute top-1/2 left-1/2 hidden size-9 -translate-1/2 place-items-center rounded-full border border-[#45624a] bg-dark-background text-dark-secondary lg:grid"
            >→</span
          >
        </div>
      {:else}
        <div
          class="flex flex-wrap items-center gap-4 rounded-3xl border border-white/10 bg-dark-surface p-5"
        >
          <p role="status" class="text-dark-text-muted">
            {dictionary.retryMessage()}
          </p>
          <button
            type="button"
            onclick={() => (example = loadExample())}
            class="cursor-pointer rounded-full border border-dark-secondary/40 px-4 py-2 text-sm text-dark-secondary hover:bg-dark-primary/10"
            >{dictionary.retryButtonLabel()}</button
          >
        </div>
      {/if}
    {/await}
  </section>
</AVariantShell>
