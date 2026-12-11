import { createQuery, keepPreviousData } from "@tanstack/svelte-query";
import { readable, type Readable } from "svelte/store";
import { client } from "../client/client.gen";
import type {
  LocalizedNames,
  ProfileSubstituteSearchResponse,
  SearchSubstitutesByProfileData,
  SearchSubstitutesByProfileErrors,
  SearchSubstitutesByProfileResponses,
  SearchSubstitutesData,
  SearchSubstitutesErrors,
  SearchSubstitutesResponses,
  SubstituteSearchResponse,
} from "../client/types.gen";
import { getDictionary } from "./i18n";
import type { CommittedSubstitutionInput } from "./interactionState";
import { queryClient } from "./queryClient";

export const SUBSTITUTE_SEARCH_QUERY_KEY_PREFIX = [
  "substitute-search",
] as const;

/** Virtual selected-food ID for a transient profile result page. */
export const PROFILE_SELECTED_FOOD_ID = 0;

export function isSubstitutionSearchLocked(): boolean {
  return (
    queryClient.isFetching({
      queryKey: SUBSTITUTE_SEARCH_QUERY_KEY_PREFIX,
    }) > 0
  );
}

export const substitutionSearchLock: Readable<boolean> = readable(
  isSubstitutionSearchLocked(),
  (set) => {
    const update = () => {
      set(isSubstitutionSearchLocked());
    };
    update();
    return queryClient.getQueryCache().subscribe(update);
  },
);

/** Resets one search page so a new selection always obtains fresh data. */
export function resetSubstitutionSearch(
  committed: CommittedSubstitutionInput,
): void {
  queryClient.resetQueries({
    queryKey: substitutionSearchKey(committed, committed.pageIndex),
    exact: true,
  });
}

export interface SubstitutionSearchQueryInput {
  committed: () => CommittedSubstitutionInput | undefined;
}

export interface RetainedPageQueryInput extends SubstitutionSearchQueryInput {
  displayedPageIndex: () => number | undefined;
}

/** Stable identity of one catalog or profile substitution subject. */
function substitutionIdentity(
  committed: CommittedSubstitutionInput,
): readonly unknown[] {
  return committed.kind === "catalog"
    ? ["catalog", committed.foodObjectId]
    : [
        "profile",
        committed.macroProfile.protein,
        committed.macroProfile.carbohydrate,
        committed.macroProfile.fat,
      ];
}

function substitutionSearchKey(
  committed: CommittedSubstitutionInput,
  pageIndex: number,
): readonly unknown[] {
  return [
    ...SUBSTITUTE_SEARCH_QUERY_KEY_PREFIX,
    ...substitutionIdentity(committed),
    pageIndex,
  ];
}

/** Localized synthetic names for the transient custom meal. */
function profileSelectedNames(): LocalizedNames {
  return {
    en: getDictionary("en").yourMealLabel(),
    pl: getDictionary("pl").yourMealLabel(),
  };
}

/** Adapts a profile response to the shared selected-food page shape. */
function normalizeProfilePage(
  page: ProfileSubstituteSearchResponse,
): SubstituteSearchResponse {
  return {
    pageIndex: page.pageIndex,
    totalEligibleCount: page.totalEligibleCount,
    hasMore: page.hasMore,
    selectedFood: {
      foodObjectId: PROFILE_SELECTED_FOOD_ID,
      names: profileSelectedNames(),
      macroProfile: page.macroProfile,
      baseUnit: "g",
    },
    items: page.items,
  };
}

/** Seed the active page before mounting a restored search. */
export function restoreSubstitutionPage(page: SubstituteSearchResponse): void {
  const committed: CommittedSubstitutionInput =
    page.selectedFood.foodObjectId > 0
      ? {
          kind: "catalog",
          foodObjectId: page.selectedFood.foodObjectId,
          pageIndex: page.pageIndex,
        }
      : {
          kind: "profile",
          macroProfile: page.selectedFood.macroProfile,
          pageIndex: page.pageIndex,
        };
  queryClient.setQueryData(
    substitutionSearchKey(committed, page.pageIndex),
    page,
  );
}

export function createSubstitutionSearchQuery(
  input: SubstitutionSearchQueryInput,
) {
  return createQuery(
    () => {
      const committed = input.committed();
      const queryKey =
        committed === undefined
          ? SUBSTITUTE_SEARCH_QUERY_KEY_PREFIX
          : substitutionSearchKey(committed, committed.pageIndex);
      return {
        queryKey,
        queryFn: async ({ signal }) => {
          const active = input.committed();
          if (active === undefined) {
            throw new Error("substitution search started without a selection");
          }
          if (active.kind === "profile") {
            return normalizeProfilePage(
              await searchSubstitutesByProfile({
                macroProfile: active.macroProfile,
                pageIndex: active.pageIndex,
                signal,
              }),
            );
          }
          return searchSubstitutes({
            foodObjectId: active.foodObjectId,
            pageIndex: active.pageIndex,
            signal,
          });
        },
        enabled: committed !== undefined,
        placeholderData: keepPreviousData,
        staleTime: Infinity,
        retry: false,
        retryOnMount: false,
        refetchOnMount: false,
        refetchOnReconnect: false,
        refetchOnWindowFocus: false,
        gcTime: 0,
      };
    },
    () => queryClient,
  );
}

export function createRetainedPageQuery(input: RetainedPageQueryInput) {
  return createQuery(
    () => {
      const committed = input.committed();
      const displayed = input.displayedPageIndex();
      const queryKey =
        committed === undefined || displayed === undefined
          ? SUBSTITUTE_SEARCH_QUERY_KEY_PREFIX
          : substitutionSearchKey(committed, displayed);
      return {
        queryKey,

        enabled: false,
        staleTime: Infinity,
        retry: false,
        retryOnMount: false,
        refetchOnMount: false,
        refetchOnReconnect: false,
        refetchOnWindowFocus: false,
        gcTime: 0,
      };
    },
    () => queryClient,
  );
}

export function searchSubstitutes(options: {
  foodObjectId: number;
  pageIndex: number;
  signal?: AbortSignal;
  headers?: HeadersInit;
}): Promise<SubstituteSearchResponse> {
  const data: SearchSubstitutesData = {
    url: "/api/v1/substitutes/search",
    body: {
      foodObjectId: options.foodObjectId,
      pageIndex: options.pageIndex,
    },
  };
  return client.post<
    SearchSubstitutesResponses,
    SearchSubstitutesErrors,
    true,
    "data"
  >({
    ...data,
    signal: options.signal,
    headers: options.headers,
    throwOnError: true,
    responseStyle: "data",
  });
}

/** Fetches one profile-based substitution page from the backend. */
export function searchSubstitutesByProfile(options: {
  macroProfile: {
    protein: number;
    carbohydrate: number;
    fat: number;
  };
  pageIndex: number;
  signal?: AbortSignal;
  headers?: HeadersInit;
}): Promise<ProfileSubstituteSearchResponse> {
  const data: SearchSubstitutesByProfileData = {
    url: "/api/v1/substitutes/search-by-profile",
    body: {
      macroProfile: options.macroProfile,
      pageIndex: options.pageIndex,
    },
  };
  return client.post<
    SearchSubstitutesByProfileResponses,
    SearchSubstitutesByProfileErrors,
    true,
    "data"
  >({
    ...data,
    signal: options.signal,
    headers: options.headers,
    throwOnError: true,
    responseStyle: "data",
  });
}
