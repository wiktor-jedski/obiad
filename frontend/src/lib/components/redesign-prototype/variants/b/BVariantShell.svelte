<script module lang="ts">
  import type { Snippet } from "svelte";
  import type { InterfaceLanguage, Messages } from "../../../../i18n";
  import type { SearchSession } from "../../searchSession.svelte";
  import { prototypeLabels } from "../../labels";

  /** The ruled search field shared by both paper search pages. */
  export { searchField };
</script>

<script lang="ts">
  import PrototypeNav from "../../PrototypeNav.svelte";
  import { currentVariantHref } from "../../variant";

  let {
    active,
    children,
  }: {
    active: "home" | "results" | "sources" | "meal";
    children: Snippet;
  } = $props();
</script>

{#snippet searchField(
  search: SearchSession,
  dictionary: Messages,
  language: InterfaceLanguage,
  large: boolean,
)}
  <div class="relative min-w-0">
    <label
      for="paper-search"
      class="mb-1 block font-data text-[0.7rem] font-semibold tracking-[0.14em] uppercase text-[#923b28]"
      >{dictionary.searchLabel()}</label
    >
    <div
      class="flex items-center gap-3 border-b-2 border-current focus-within:border-[#a23e28]"
    >
      <input
        id="paper-search"
        type="text"
        role="combobox"
        autocomplete="off"
        spellcheck="false"
        aria-autocomplete="list"
        aria-expanded={search.open}
        aria-controls={search.listboxId}
        aria-activedescendant={search.activeOptionId}
        value={search.query}
        placeholder={dictionary.searchPlaceholder()}
        oninput={search.onInput}
        onkeydown={search.onKeydown}
        onfocus={search.onFocus}
        onblur={search.onBlur}
        class="min-w-0 flex-1 appearance-none rounded-none border-none bg-transparent pt-1 pb-3 font-nutrition leading-tight tracking-[-0.045em] outline-none placeholder:text-[#625d51] {large
          ? 'text-4xl sm:text-6xl lg:text-7xl'
          : 'text-3xl sm:text-4xl'}"
      />
      <svg
        viewBox="0 0 32 32"
        fill="none"
        stroke="currentColor"
        stroke-width="1.7"
        aria-hidden="true"
        class="size-6 shrink-0 text-[#923b28] sm:size-8"
        ><circle cx="13" cy="13" r="8.5" /><path d="m20 20 8 8" /></svg
      >
    </div>
    <ul
      id={search.listboxId}
      role="listbox"
      aria-label={dictionary.suggestionsListLabel()}
      hidden={!search.open}
      class="absolute inset-x-0 top-full z-20 max-h-80 overflow-y-auto overscroll-contain border-x border-b border-[#14120e]/25 bg-[#fbf8f0]"
    >
      {#each search.items as item, i (item.foodObjectId)}
        <li
          role="option"
          id={search.optionId(item)}
          aria-selected={search.activeIndex === i}
          tabindex="-1"
          onpointerdown={(event) => event.preventDefault()}
          onclick={() => search.select(item)}
          onkeydown={(event) => {
            if (event.key === "Enter") search.select(item);
          }}
          class="flex cursor-pointer items-baseline gap-4 border-b border-[#14120e]/15 px-3 py-2 font-nutrition text-xl last:border-none hover:bg-[#eae4d7] aria-selected:bg-[#eae4d7] sm:text-2xl"
        >
          <span
            aria-hidden="true"
            class="font-data text-[0.65rem] text-[#923b28]"
            >{String(i + 1).padStart(2, "0")}</span
          >{item.names[language]}
        </li>
      {/each}
    </ul>
    {#if search.open && !search.items.length}<p
        role="status"
        class="mt-2 text-sm"
      >
        {prototypeLabels(language).noSuggestions}
      </p>{/if}
  </div>
{/snippet}

<div
  class="min-h-dvh bg-[#f4f1e8] font-ui text-[#181711] selection:bg-[#a43c29] selection:text-white [color-scheme:light] [&_:focus-visible]:outline-2 [&_:focus-visible]:outline-offset-2 [&_:focus-visible]:outline-[#963c29]"
>
  <div class="mx-auto max-w-[86rem] px-4 pb-32 sm:px-9 lg:px-16">
    <header
      class="flex flex-wrap items-end justify-between gap-x-6 gap-y-3 border-b-[3px] border-current py-4 sm:py-5"
    >
      <a
        href={currentVariantHref("/")}
        aria-label="obiad"
        class="flex w-fit items-center gap-3 sm:gap-5"
      >
        <span
          class="font-nutrition font-black leading-[0.82] tracking-[-0.085em] {active ===
          'home'
            ? 'text-[5.5rem] sm:text-[8.5rem] lg:text-[10.75rem]'
            : 'text-[3.5rem] sm:text-[4.5rem]'}">obiad</span
        >
        <svg
          viewBox="0 0 96 88"
          aria-hidden="true"
          fill="none"
          stroke="currentColor"
          stroke-linecap="round"
          stroke-linejoin="round"
          class="-rotate-12 text-[#a43c29] {active === 'home'
            ? 'h-16 sm:h-24 lg:h-32'
            : 'h-11 sm:h-14'}"
        >
          <path
            stroke-width="3.4"
            d="M50 24C30 10 5 24 6 48c1 24 21 34 39 34 28 1 43-17 43-37-1-21-19-32-38-21Z"
          />
          <path
            stroke-width="2.7"
            d="M46 35c-5-9-18-11-25-3-7 8-7 22-1 29 7 8 13 3 19-4 4-5 10-12 7-22Zm9 1c6-11 19-11 23-1 6 14-1 30-10 33-10 3-10-6-12-15-2-9-5-10-1-17ZM37 68c3-10 8-16 13-13 3 3 7 13 6 16-1 4-17 5-19-3Z"
          />
          <path
            stroke-width="2.5"
            d="M49 25c-8-4-10-10-8-16 4 2 7 6 10 11 2-8 9-14 16-16-2 7-6 14-11 18 7-4 13-3 17 0-7 1-13 4-18 7"
          />
          <g stroke-width="3.5"
            ><path
              d="m22 42 5 2m-6 6 5-1m6-14 1 4m28-4-1 4m11 2-5 3m6 4-4 1m-21 17 1-4"
            /></g
          >
        </svg>
      </a>
      <div
        class="pb-0.5 [&_nav]:flex-wrap [&_nav]:gap-1 [&_nav]:font-data [&_nav_a]:rounded-none [&_nav_a]:px-2 [&_nav_a]:text-xs [&_nav_a]:uppercase [&_nav_a[aria-current=page]]:bg-transparent [&_nav_a[aria-current=page]]:text-[#923b28] [&_nav_a[aria-current=page]]:underline [&_nav_a[aria-current=page]]:underline-offset-4 [&_nav_div]:ml-1 [&_nav_div]:rounded-none [&_nav_button]:rounded-none [&_nav_button[aria-pressed=true]]:bg-[#923b28] [&_nav_button[aria-pressed=true]]:text-white"
      >
        <PrototypeNav {active} tone="light" />
      </div>
    </header>
    <main>{@render children()}</main>
  </div>
</div>
