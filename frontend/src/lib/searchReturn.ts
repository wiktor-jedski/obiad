import type {
  MacroProfile,
  SubstituteSearchResponse,
} from "../client/types.gen";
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

/** Reads a snapshot only when the browser returns to a matching result entry. */
export function readSearchReturn(
  route: AppRoute,
  profile?: MacroProfile,
): SearchReturn | undefined {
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
  const selected = candidate.interaction.selected;
  if (
    route.name === "substitutions" &&
    selected.kind === "catalog" &&
    selected.foodObjectId === route.mealId
  ) {
    return candidate;
  }
  if (
    route.name === "macroSubstitutions" &&
    profile !== undefined &&
    selected.kind === "profile" &&
    selected.macroProfile.protein === profile.protein &&
    selected.macroProfile.carbohydrate === profile.carbohydrate &&
    selected.macroProfile.fat === profile.fat
  ) {
    return candidate;
  }
  return undefined;
}
