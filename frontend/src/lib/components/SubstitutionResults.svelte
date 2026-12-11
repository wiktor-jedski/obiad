<script lang="ts">
  import ResultsView from "./ResultsView.svelte";
  import { interactionState } from "../interactionState";
  import {
    createRetainedPageQuery,
    createSubstitutionSearchQuery,
    PROFILE_SELECTED_FOOD_ID,
    substitutionSearchLock,
  } from "../substitutionSearch";
  import type { SearchReturn } from "../searchReturn";
  import type { SubstituteSearchResponse } from "../../client/types.gen";

  let { restored }: { restored?: SearchReturn } = $props();

  const interaction = $derived($interactionState);
  const pageIndex = $derived(
    interaction.name === "empty" ? undefined : interaction.pageIndex,
  );
  const committed = $derived(
    interaction.name === "empty" || pageIndex === undefined
      ? undefined
      : interaction.selected.kind === "catalog"
        ? {
            kind: "catalog" as const,
            foodObjectId: interaction.selected.foodObjectId,
            pageIndex,
          }
        : {
            kind: "profile" as const,
            macroProfile: interaction.selected.macroProfile,
            pageIndex,
          },
  );

  function responseMatchesSelection(data: SubstituteSearchResponse): boolean {
    if (interaction.name === "empty") return false;
    if (interaction.selected.kind === "catalog") {
      return (
        data.selectedFood.foodObjectId === interaction.selected.foodObjectId
      );
    }
    const profile = data.selectedFood.macroProfile;
    return (
      data.selectedFood.foodObjectId === PROFILE_SELECTED_FOOD_ID &&
      profile.protein === interaction.selected.macroProfile.protein &&
      profile.carbohydrate === interaction.selected.macroProfile.carbohydrate &&
      profile.fat === interaction.selected.macroProfile.fat
    );
  }
  const substitutionSearch = createSubstitutionSearchQuery({
    committed: () => committed,
  });
  const displayedPageIndex = $derived(
    interaction.name === "empty"
      ? undefined
      : interaction.name === "loadingMore"
        ? interaction.pageIndex - 1
        : interaction.pageIndex,
  );

  // Keep the prior query alive so failed pagination rolls back without a refetch.
  createRetainedPageQuery({
    committed: () => committed,
    displayedPageIndex: () => displayedPageIndex,
  });
  const locked = $derived(
    $substitutionSearchLock || interaction.name === "loadingMore",
  );

  $effect(() => {
    const data = substitutionSearch.data;
    if (
      data !== undefined &&
      !substitutionSearch.isPlaceholderData &&
      responseMatchesSelection(data) &&
      interaction.name !== "empty" &&
      interaction.selected.kind === "catalog"
    ) {
      interactionState.adoptSelectedNames(data.selectedFood.names);
    }
  });

  $effect(() => {
    const data = substitutionSearch.data;
    if (
      (interaction.name === "loadingNew" ||
        interaction.name === "loadingMore" ||
        interaction.name === "newSearchFailure") &&
      data !== undefined &&
      !substitutionSearch.isPlaceholderData &&
      responseMatchesSelection(data) &&
      data.pageIndex === pageIndex
    ) {
      interactionState.applySearchResult(data.items.length > 0);
    }
  });

  $effect(() => {
    if (
      interaction.name === "loadingNew" &&
      substitutionSearch.error !== null
    ) {
      interactionState.applyNewSearchFailure();
    }
  });

  $effect(() => {
    if (
      interaction.name === "loadingMore" &&
      substitutionSearch.error !== null
    ) {
      interactionState.applyMoreFailure();
    }
  });

  function loadMore(): void {
    if (!locked) interactionState.loadNextPage();
  }

  function retrySearch(): void {
    if (!locked) void substitutionSearch.refetch();
  }
</script>

{#if interaction.name !== "empty"}
  {#key interaction.selected}
    <ResultsView
      {interaction}
      restored={restored?.interaction.selected === interaction.selected
        ? restored
        : undefined}
      response={substitutionSearch.isPlaceholderData
        ? undefined
        : substitutionSearch.data}
      {locked}
      onmore={loadMore}
      onretry={retrySearch}
    />
  {/key}
{/if}
