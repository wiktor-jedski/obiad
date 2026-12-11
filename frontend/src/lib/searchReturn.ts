import type { SubstituteSearchResponse } from "../client/types.gen";
import type { InteractionState, QuantityUnit } from "./interactionState";
import type { AppRoute } from "./route";

/** Committed results to restore if the browser discards the result document. */
export interface SearchReturn {
  interaction: Extract<
    InteractionState,
    { name: "results" | "zeroResults" | "moreFailure" }
  >;
  pages: SubstituteSearchResponse[];
  enteredBaseQuantity?: number;
  chosenUnit?: QuantityUnit;
  scrollY: number;
}

let provider: (() => SearchReturn | undefined) | undefined;

/** Registers the mounted results snapshot provider. */
export function registerSearchReturnProvider(
  next: () => SearchReturn | undefined,
): () => void {
  provider = next;
  return () => {
    if (provider === next) provider = undefined;
  };
}

/** Saves the mounted results into the current history entry. */
export function saveSearchReturn(): void {
  const snapshot = provider?.();
  if (snapshot === undefined) return;
  history.replaceState({ ...history.state, searchReturn: snapshot }, "");
  history.scrollRestoration = "manual";
}

/** Reads a snapshot only when the browser returns to a result entry. */
export function readSearchReturn(route: AppRoute): SearchReturn | undefined {
  const navigation = performance.getEntriesByType("navigation")[0];
  if (
    !(navigation instanceof PerformanceNavigationTiming) ||
    navigation.type !== "back_forward"
  ) {
    return undefined;
  }
  // SAFETY: Only saveSearchReturn writes this history entry's snapshot.
  const candidate = history.state?.searchReturn as SearchReturn | undefined;
  if (candidate === undefined || !Array.isArray(candidate.pages)) {
    return undefined;
  }
  if (
    route.name === "substitutions" &&
    candidate.interaction.selected.foodObjectId === route.mealId
  ) {
    return candidate;
  }
  return undefined;
}
