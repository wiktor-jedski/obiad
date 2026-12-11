import { writable, type Readable } from "svelte/store";
import type { AllowedQuantity, LocalizedNames } from "../client/types.gen";
import type { InterfaceLanguage } from "./i18n";
import {
  isSubstitutionSearchLocked,
  resetSubstitutionSearch,
} from "./substitutionSearch";

/** Supported portion units. */
export type QuantityUnit = "serving" | "g" | "ml";

/** Selected suggestion and its advertised quantity limits. */
export interface SelectedFoodObject {
  readonly foodObjectId: number;

  readonly names: { readonly en: string; readonly pl: string };

  readonly quantity: { readonly value: number; readonly unit: QuantityUnit };

  readonly allowedQuantities: readonly AllowedQuantity[];

  readonly capturedLanguage: InterfaceLanguage;
}

/** Search interaction before a food is selected. */
export interface EmptyInteractionState {
  readonly name: "empty";

  readonly query: string;

  readonly focused: boolean;
}

/** Shared request state; the results view owns the editable portion. */
export interface SubstitutionSearchInteractionState {
  readonly query: string;

  readonly focused: boolean;

  readonly selected: SelectedFoodObject;

  readonly pageIndex: number;
}

/** Quantity-independent identity of one substitution page. */
export interface CommittedSubstitutionInput {
  readonly foodObjectId: number;

  readonly pageIndex: number;
}

/** A new food search is pending. */
export interface LoadingNewInteractionState extends SubstitutionSearchInteractionState {
  readonly name: "loadingNew";
}

/** The next substitution page is pending. */
export interface LoadingMoreInteractionState extends SubstitutionSearchInteractionState {
  readonly name: "loadingMore";
}

/** The current search has substitutes. */
export interface ResultsInteractionState extends SubstitutionSearchInteractionState {
  readonly name: "results";
}

/** The current search has no substitutes. */
export interface ZeroResultsInteractionState extends SubstitutionSearchInteractionState {
  readonly name: "zeroResults";
}

/** The initial search failed and can be retried. */
export interface NewSearchFailureInteractionState extends SubstitutionSearchInteractionState {
  readonly name: "newSearchFailure";
}

/** Pagination failed while earlier results remain available. */
export interface MoreFailureInteractionState extends SubstitutionSearchInteractionState {
  readonly name: "moreFailure";
}

/** Search and request states exposed to the application. */
export type InteractionState =
  | EmptyInteractionState
  | LoadingNewInteractionState
  | LoadingMoreInteractionState
  | ResultsInteractionState
  | ZeroResultsInteractionState
  | NewSearchFailureInteractionState
  | MoreFailureInteractionState;

/** Transitions for selecting foods and loading substitution pages. */
export interface InteractionStateStore extends Readable<InteractionState> {
  setQuery: (query: string) => void;

  setFocused: (focused: boolean) => void;

  startSubstitution: (
    foodObjectId: number,
    names: LocalizedNames | undefined,
    language: InterfaceLanguage,
  ) => void;

  adoptSelectedNames: (names: LocalizedNames) => void;

  applySearchResult: (hasItems: boolean) => void;

  applyNewSearchFailure: () => void;

  applyMoreFailure: () => void;

  restore: (
    state:
      | ResultsInteractionState
      | ZeroResultsInteractionState
      | MoreFailureInteractionState,
  ) => void;
  loadNextPage: () => void;

  reset: () => void;
}

/** Creates an isolated search interaction store. */
export function createInteractionState(): InteractionStateStore {
  const { subscribe, update, set } = writable<InteractionState>({
    name: "empty",
    query: "",
    focused: false,
  });
  return {
    subscribe,
    restore: set,
    setQuery(query) {
      update((state) => ({ ...state, query }));
    },
    setFocused(focused) {
      update((state) => ({ ...state, focused }));
    },
    startSubstitution(foodObjectId, names, language) {
      resetSubstitutionSearch(foodObjectId, 0);
      set({
        name: "loadingNew",
        query: names?.[language] ?? "",
        focused: false,
        selected: {
          foodObjectId,
          names: names ?? { en: "", pl: "" },
          quantity: { value: 100, unit: "g" },
          allowedQuantities: [{ unit: "g", maximumValue: 100000 }],
          capturedLanguage: language,
        },
        pageIndex: 0,
      });
    },
    adoptSelectedNames(names) {
      update((state) => {
        if (
          state.name === "empty" ||
          (state.selected.names.en === names.en &&
            state.selected.names.pl === names.pl)
        ) {
          return state;
        }
        const query =
          state.query === ""
            ? names[state.selected.capturedLanguage]
            : state.query;
        return { ...state, query, selected: { ...state.selected, names } };
      });
    },
    applySearchResult(hasItems) {
      update((state) => {
        if (
          state.name !== "loadingNew" &&
          state.name !== "loadingMore" &&
          state.name !== "newSearchFailure"
        ) {
          return state;
        }
        return {
          ...state,
          name: hasItems ? "results" : "zeroResults",
        };
      });
    },
    applyNewSearchFailure() {
      update((state) => {
        if (state.name !== "loadingNew") {
          return state;
        }
        return { ...state, name: "newSearchFailure" };
      });
    },
    applyMoreFailure() {
      update((state) => {
        if (state.name !== "loadingMore") {
          return state;
        }

        return {
          ...state,
          name: "moreFailure",
          pageIndex: state.pageIndex - 1,
        };
      });
    },
    loadNextPage() {
      if (isSubstitutionSearchLocked()) {
        return;
      }
      update((state) => {
        if (state.name !== "results" && state.name !== "moreFailure") {
          return state;
        }
        return {
          ...state,
          name: "loadingMore",
          pageIndex: state.pageIndex + 1,
        };
      });
    },
    reset() {
      update(() => ({ name: "empty", query: "", focused: false }));
    },
  };
}

/** Shared application search interaction. */
export const interactionState: InteractionStateStore = createInteractionState();
