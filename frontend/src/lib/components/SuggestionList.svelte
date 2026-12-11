<script lang="ts">
  import { getDictionary } from "../i18n";
  import { interfaceLanguage } from "../interfaceLanguage";
  import { SUGGESTIONS_LISTBOX_ID, suggestionOptionId } from "../suggestions";
  import type { FoodSuggestion } from "../../client/types.gen";

  /**
   * Listbox for ranked suggestions with stable ids and active-option styling.
   * Pointer activation preserves Search focus through the parent callback.
   */

  interface Props {
    /** Suggestions in ranked order. */
    items: FoodSuggestion[];
    /** Zero-based index of the keyboard-active option. */
    activeIndex: number;
    /** Search Query whose change resets the scroll position. */
    resetKey: string;
    /** Whether substitution requests are locked. */
    locked?: boolean;
    /** Handles pointer activation of one option. */
    onselect: (item: FoodSuggestion) => void;
  }

  let {
    items,
    activeIndex,
    resetKey,
    locked = false,
    onselect,
  }: Props = $props();
  /** The active Interface Language for the localized option names. */
  const language = $derived($interfaceLanguage);
  /** The active dictionary for the panel's accessible name. */
  const dictionary = $derived(getDictionary(language));

  const MAX_PANEL_HEIGHT = 8 * 36 + 1;
  const VIEWPORT_GAP = 16;

  let panelElement = $state<HTMLDivElement>();
  let panelHeight = $state(MAX_PANEL_HEIGHT);
  let scrollElement = $state<HTMLDivElement>();
  let showTopShadow = $state(false);
  let showBottomShadow = $state(false);
  const scrollHeight = $derived(Math.max(0, panelHeight - 1));

  /** Updates the direction shadows from the native scroll position. */
  function updateShadows(): void {
    if (scrollElement === undefined) {
      return;
    }
    showTopShadow = scrollElement.scrollTop > 0;
    showBottomShadow =
      scrollElement.scrollTop + scrollElement.clientHeight <
      scrollElement.scrollHeight - 1;
  }

  /** Fits the panel between Search and the visible viewport boundary. */
  function watchViewport(element: HTMLDivElement) {
    const updateHeight = () => {
      const viewport = window.visualViewport;
      const viewportBottom = viewport
        ? viewport.offsetTop + viewport.height
        : window.innerHeight;
      const available = Math.max(
        0,
        Math.floor(
          viewportBottom - element.getBoundingClientRect().top - VIEWPORT_GAP,
        ),
      );
      panelHeight = Math.min(MAX_PANEL_HEIGHT, available);
    };

    updateHeight();
    window.addEventListener("resize", updateHeight);
    window.visualViewport?.addEventListener("resize", updateHeight);
    window.visualViewport?.addEventListener("scroll", updateHeight);
    return () => {
      window.removeEventListener("resize", updateHeight);
      window.visualViewport?.removeEventListener("resize", updateHeight);
      window.visualViewport?.removeEventListener("scroll", updateHeight);
    };
  }

  $effect(() => {
    if (panelElement !== undefined) {
      return watchViewport(panelElement);
    }
  });

  $effect(() => {
    if (scrollElement !== undefined && resetKey !== "" && items.length > 0) {
      scrollElement.scrollTop = 0;
      updateShadows();
    }
  });

  $effect(() => {
    if (scrollElement !== undefined) {
      scrollElement.style.maxHeight = `${scrollHeight}px`;
      updateShadows();
    }
  });
</script>

<div
  data-suggestion-panel
  bind:this={panelElement}
  style:max-height={`${panelHeight}px`}
  class="absolute top-full left-0 z-20 w-full overflow-hidden rounded-b-[28px] border border-t-0 border-solid border-dark-secondary bg-dark-surface {panelHeight <=
  0
    ? 'invisible'
    : ''}"
>
  <div
    bind:this={scrollElement}
    data-suggestion-scroll
    id={SUGGESTIONS_LISTBOX_ID}
    role="listbox"
    aria-label={dictionary.suggestionsListLabel()}
    tabindex="-1"
    onscroll={updateShadows}
    class="overflow-y-auto overscroll-contain [scrollbar-width:none] [-ms-overflow-style:none] [&::-webkit-scrollbar]:hidden"
  >
    {#each items as item, index (item.foodObjectId)}
      <!-- svelte-ignore a11y_interactive_supports_focus -->
      <!-- svelte-ignore a11y_click_events_have_key_events -->
      <div
        id={suggestionOptionId(item.foodObjectId)}
        role="option"
        aria-selected={index === activeIndex}
        aria-disabled={locked ? "true" : undefined}
        onmousedown={(event) => event.preventDefault()}
        onclick={() => {
          if (!locked) {
            onselect(item);
          }
        }}
        class="flex items-center py-1.5 pl-[calc(1.75rem+0.5em)] pr-4 text-base {locked
          ? 'cursor-not-allowed opacity-60'
          : ''} {index === activeIndex
          ? 'bg-dark-primary text-dark-text-on-bright'
          : 'text-dark-text-primary'}"
      >
        {item.names[language]}
      </div>
    {/each}
  </div>
  {#if showTopShadow}
    <div
      aria-hidden="true"
      data-suggestion-top-shadow
      class="pointer-events-none absolute inset-0 shadow-[inset_0_16px_12px_-12px_var(--color-dark-text-on-bright)]"
    ></div>
  {/if}
  {#if showBottomShadow}
    <div
      aria-hidden="true"
      data-suggestion-bottom-shadow
      class="pointer-events-none absolute inset-0 shadow-[inset_0_-16px_12px_-12px_var(--color-dark-text-on-bright)]"
    ></div>
  {/if}
</div>
