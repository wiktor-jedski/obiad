import { fromStore } from "svelte/store";
import {
  SUGGESTIONS_LISTBOX_ID,
  createSuggestionsQuery,
  suggestionOptionId,
} from "../../suggestions";
import { interfaceLanguage } from "../../interfaceLanguage";
import { isNormalizedEmptySearchQuery } from "../../searchQuery";
import { prototypeSession } from "./prototypeState.svelte";
import { currentVariantHref } from "./variant";
import type { FoodSuggestion } from "../../../client/types.gen";

/** Search field state shared by every design candidate. */
export interface SearchSession {
  /** Current draft text. */
  readonly query: string;
  /** Whether the field holds focus. */
  readonly focused: boolean;
  /** Whether the suggestion panel is open. */
  readonly open: boolean;
  /** Loaded suggestions in ranked order. */
  readonly items: readonly FoodSuggestion[];
  /** Zero-based index of the keyboard-active suggestion. */
  readonly activeIndex: number;
  /** Accessible id of the keyboard-active suggestion. */
  readonly activeOptionId: string | undefined;
  /** Accessible id of the suggestion listbox. */
  readonly listboxId: string;
  /** Applies draft text. */
  onInput: (event: Event) => void;
  /** Handles keyboard navigation and selection. */
  onKeydown: (event: KeyboardEvent) => void;
  /** Marks the field as focused. */
  onFocus: () => void;
  /** Marks the field as blurred. */
  onBlur: () => void;
  /** Commits one suggestion as the searched food. */
  select: (item: FoodSuggestion) => void;
  /** Returns the accessible id of one suggestion. */
  optionId: (item: FoodSuggestion) => string;
}

/** Creates the prototype search session backed by the live suggestions API. */
export function createSearchSession(): SearchSession {
  const languageStore = fromStore(interfaceLanguage);
  const language = $derived(languageStore.current);
  let query = $state("");
  let focused = $state(false);
  let dismissed = $state(false);
  let activeIndex = $state(0);

  const suggestions = createSuggestionsQuery({
    query: () => query,
    focused: () => focused,
    language: () => language,
    active: () => true,
  });
  const items = $derived(suggestions.data?.items);

  const open = $derived(
    focused &&
      !isNormalizedEmptySearchQuery(query) &&
      items !== undefined &&
      !dismissed,
  );

  function onInput(event: Event): void {
    const field = event.currentTarget;
    if (!(field instanceof HTMLInputElement)) return;
    dismissed = false;
    activeIndex = 0;
    query = field.value;
  }

  function onKeydown(event: KeyboardEvent): void {
    const key = event.key;
    if (key === "ArrowDown" || key === "ArrowUp") {
      if (!open || items === undefined) return;
      event.preventDefault();
      const lastIndex = items.length - 1;
      activeIndex =
        key === "ArrowDown"
          ? Math.min(activeIndex + 1, lastIndex)
          : Math.max(activeIndex - 1, 0);
      return;
    }
    if (key === "Enter") {
      if (open && items !== undefined && items.length > 0) {
        event.preventDefault();
        select(items[activeIndex]);
      }
      return;
    }
    if (key === "Escape" && open) {
      event.preventDefault();
      dismissed = true;
    }
  }

  function onFocus(): void {
    dismissed = false;
    activeIndex = 0;
    focused = true;
  }

  function onBlur(): void {
    focused = false;
  }

  function select(item: FoodSuggestion): void {
    query = item.names[language];
    focused = false;
    dismissed = true;
    prototypeSession.remember(item);
    window.location.href = currentVariantHref("/results");
  }

  return {
    get query() {
      return query;
    },
    get focused() {
      return focused;
    },
    get open() {
      return open;
    },
    get items() {
      return items ?? [];
    },
    get activeIndex() {
      return activeIndex;
    },
    get activeOptionId() {
      if (!open || items === undefined || items.length === 0) return undefined;
      return suggestionOptionId(items[activeIndex].foodObjectId);
    },
    listboxId: SUGGESTIONS_LISTBOX_ID,
    onInput,
    onKeydown,
    onFocus,
    onBlur,
    select,
    optionId: (item) => suggestionOptionId(item.foodObjectId),
  };
}
