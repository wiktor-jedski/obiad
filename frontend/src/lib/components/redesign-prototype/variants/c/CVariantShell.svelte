<script module lang="ts">
  import type { InterfaceLanguage, Messages } from "../../../../i18n";
  import type { SearchSession } from "../../searchSession.svelte";
  import { prototypeLabels } from "../../labels";

  /** Renders the console prompt and its keyboard-controlled result list. */
  export { commandPrompt };
</script>

<script lang="ts">
  import type { Snippet } from "svelte";
  import { currentVariantHref } from "../../variant";
  import PrototypeNav from "../../PrototypeNav.svelte";

  let {
    active,
    children,
  }: { active: "home" | "results" | "sources" | "meal"; children: Snippet } =
    $props();
  const path = window.location.pathname;

  function focusPrompt(event: KeyboardEvent): void {
    if (
      event.key !== "/" ||
      event.ctrlKey ||
      event.altKey ||
      event.metaKey ||
      event.defaultPrevented
    )
      return;
    if (
      event.target instanceof HTMLElement &&
      (event.target.matches("input, textarea, select") ||
        event.target.isContentEditable)
    )
      return;
    const input = document.getElementById("c-command");
    if (!input) return;
    event.preventDefault();
    input.focus();
  }
</script>

{#snippet commandPrompt(
  search: SearchSession,
  dictionary: Messages,
  language: InterfaceLanguage,
)}
  <div class="relative z-10">
    <div
      class="flex items-center gap-3 border border-white/30 border-l-2 border-l-[#ffb86c] bg-[#161819] px-3 text-[#ffb86c] focus-within:border-[#ffb86c] sm:px-4"
    >
      <label
        for="c-command"
        class="text-xl"
        aria-label={dictionary.searchLabel()}>❯</label
      >
      <input
        id="c-command"
        type="text"
        role="combobox"
        autocomplete="off"
        spellcheck="false"
        aria-label={dictionary.searchLabel()}
        aria-expanded={search.open}
        aria-controls={search.listboxId}
        aria-autocomplete="list"
        aria-activedescendant={search.activeOptionId}
        placeholder={dictionary.searchPlaceholder()}
        value={search.query}
        oninput={search.onInput}
        onkeydown={search.onKeydown}
        onfocus={search.onFocus}
        onblur={search.onBlur}
        class="h-12 min-w-0 flex-1 border-0 bg-transparent font-data text-base text-white caret-[#ffb86c] outline-none placeholder:text-[#b2b6b9]"
      />
      <kbd
        aria-hidden="true"
        class="border border-white/25 px-1.5 text-xs leading-5 text-[#b2b6b9]"
        >/</kbd
      >
    </div>
    <div
      hidden={!search.open}
      class="absolute inset-x-0 top-full z-30 border border-t-0 border-white/25 bg-[#161819]"
    >
      <div
        role="listbox"
        id={search.listboxId}
        aria-label={dictionary.suggestionsListLabel()}
        class="max-h-72 overflow-auto"
      >
        {#each search.items as item, index (item.foodObjectId)}
          <button
            type="button"
            role="option"
            tabindex="-1"
            id={search.optionId(item)}
            aria-selected={index === search.activeIndex}
            onmousedown={(event) => event.preventDefault()}
            onclick={() => search.select(item)}
            class="grid w-full cursor-pointer grid-cols-[2ch_minmax(0,1fr)_auto] items-baseline gap-2 border-b border-white/10 px-3 py-2 text-left text-xs hover:bg-white/5 aria-selected:bg-[#ffb86c]/10 aria-selected:text-[#ffb86c]"
          >
            <span class="text-[#a2a7aa]"
              >{String(index + 1).padStart(2, "0")}</span
            >
            <span>{item.names[language]}</span><span
              class="text-[10px] text-[#aaaeb1]">#{item.foodObjectId}</span
            >
          </button>
        {/each}
      </div>
      {#if search.items.length}
        <div
          class="flex justify-between gap-2 px-3 py-1.5 text-[10px] text-[#b1b5b8]"
        >
          <span
            >{dictionary.suggestionsListLabel()} [{search.items.length}]</span
          ><kbd aria-hidden="true">↑ ↓ ↵</kbd>
        </div>
      {:else}
        <p role="status" class="px-3 py-2 text-xs text-[#b1b5b8]">
          {prototypeLabels(language).noSuggestions}
        </p>
      {/if}
    </div>
  </div>
{/snippet}

<svelte:window onkeydown={focusPrompt} />
<div
  class="min-h-dvh bg-[#08090a] font-data text-[#eef0ed] tabular-nums selection:bg-[#ffb86c] selection:text-[#08090a] [&_:focus-visible]:outline-[#ffb86c]"
>
  <header
    class="fixed inset-x-0 top-0 z-30 flex h-14 items-center justify-between gap-2 border-b border-white/15 bg-[#101214] px-3 sm:px-6 lg:px-10"
  >
    <div class="flex min-w-0 items-center gap-5">
      <a
        href={currentVariantHref("/")}
        aria-label="obiad"
        class="inline-flex items-center gap-2 text-[22px] leading-none font-bold tracking-[-0.09em] text-[#eef0ed]"
      >
        <svg
          aria-hidden="true"
          viewBox="0 0 28 28"
          class="size-6 fill-[#ffb86c]"
          ><path d="M2 5h4v11h3V5h4v11h3V5h4v12l-5 5v4h-5v-4l-8-5z" /><path
            d="M23 5h3v21h-3z"
          /></svg
        >obiad
      </a>
      <span
        class="hidden items-center gap-2 border-l border-white/20 pl-5 text-xs text-[#b0b4b8] sm:flex"
        ><span class="size-1.5 bg-[#ffb86c]"></span>{path}</span
      >
    </div>
    <div
      class="[&_a]:rounded-none [&_a]:px-1.5 [&_a]:text-xs [&_a:hover]:bg-white/10 [&_a[aria-current=page]]:bg-transparent [&_a[aria-current=page]]:text-[#ffb86c] [&_a[aria-current=page]]:underline [&_a[aria-current=page]]:underline-offset-4 [&_button]:rounded-none [&_button]:px-1.5 [&_button[aria-pressed=true]]:bg-[#ffb86c] [&_div]:rounded-none sm:[&_a]:px-3 sm:[&_button]:px-2"
    >
      <PrototypeNav {active} />
    </div>
  </header>
  <main
    class="mx-auto w-full max-w-[1680px] px-3 pt-20 pb-28 sm:px-6 lg:px-10 lg:pt-24"
  >
    {@render children()}
  </main>
</div>
