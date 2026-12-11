<script lang="ts">
  import { QueryClientProvider } from "@tanstack/svelte-query";
  import { queryClient } from "./lib/queryClient";
  import { foodPlaceholderUrl } from "./lib/assets";
  import DataSources from "./lib/components/DataSources.svelte";
  import Search from "./lib/components/Search.svelte";
  import InterfaceLanguage from "./lib/components/InterfaceLanguage.svelte";
  import SubstitutionResults from "./lib/components/SubstitutionResults.svelte";
  import { interactionState } from "./lib/interactionState";
  import LandingDialogue from "./lib/components/LandingDialogue.svelte";
  import HeaderDropdown from "./lib/components/HeaderDropdown.svelte";
  import { getDictionary } from "./lib/i18n";
  import { interfaceLanguage } from "./lib/interfaceLanguage";
  import { isNormalizedEmptySearchQuery } from "./lib/searchQuery";
  import MealPage from "./lib/components/MealPage.svelte";
  import FeelingLuckyButton from "./lib/components/FeelingLuckyButton.svelte";
  import MacroSearchPage from "./lib/components/MacroSearchPage.svelte";
  import type { SearchReturn } from "./lib/searchReturn";
  import { parseRoute } from "./lib/route";
  import { macroFormValuesFromQuery } from "./lib/macroProfile";

  let { restored }: { restored?: SearchReturn } = $props();

  const dataCommit = import.meta.env.VITE_DATA_COMMIT;
  const route = parseRoute(window.location.pathname);
  const searchPage = route.name === "search";
  const macroPage =
    route.name === "macroSearch" || route.name === "macroSubstitutions";
  const macroSearchValues = macroFormValuesFromQuery(window.location.search);
  const macroSearchRevealErrors = Object.values(macroSearchValues).some(
    (value) => value !== "",
  );
  const dictionary = $derived(getDictionary($interfaceLanguage));
  const editingDraft = $derived(
    $interactionState.name === "empty" &&
      $interactionState.focused &&
      !isNormalizedEmptySearchQuery($interactionState.query),
  );
  let suggestionPanelOpen = $state(false);
</script>

<QueryClientProvider client={queryClient}>
  <main
    data-placeholder-url={foodPlaceholderUrl}
    data-interaction-state={$interactionState.name}
    class="relative mx-auto min-h-dvh w-full max-w-[1280px] px-4 sm:px-6 lg:px-8 {searchPage &&
    $interactionState.name === 'empty'
      ? 'pt-[max(340px,calc(45dvh_-_28px))]'
      : 'pt-16'} {editingDraft
      ? 'max-sm:pt-16 [@media(max-height:500px)]:pt-16'
      : ''}"
  >
    <div class="absolute left-4 top-4 z-20 sm:left-6 lg:left-8">
      <HeaderDropdown align="left" label="obiad — menu">
        {#snippet trigger()}
          <span class="text-[30px] font-bold tracking-[-0.07em]">obiad</span>
        {/snippet}
        <nav aria-label={dictionary.navigationLabel()}>
          <a
            class="header-menu-item"
            href="/"
            aria-current={searchPage ? "page" : undefined}
            >{dictionary.mealSearchLabel()}</a
          >
          <a
            class="header-menu-item"
            href="/macro-search"
            aria-current={macroPage ? "page" : undefined}
            >{dictionary.macroSearchLabel()}</a
          >
          <a
            class="header-menu-item"
            href="/sources"
            aria-current={route.name === "sources" ? "page" : undefined}
            >{dictionary.dataSourcesHeading()}</a
          >
        </nav>
      </HeaderDropdown>
    </div>
    {#if route.name === "sources"}
      <DataSources {dataCommit} />
    {:else if route.name === "meal"}
      <MealPage id={route.mealId} />
    {:else if route.name === "substitutions"}
      <div class="relative mx-auto w-full max-w-[640px]">
        <Search />
      </div>
      <SubstitutionResults {restored} />
    {:else if route.name === "macroSubstitutions"}
      {#if $interactionState.name === "empty"}
        <MacroSearchPage search={window.location.search} revealErrors={true} />
      {:else}
        <SubstitutionResults {restored} />
      {/if}
    {:else if route.name === "macroSearch"}
      <MacroSearchPage
        search={window.location.search}
        revealErrors={macroSearchRevealErrors}
      />
    {:else}
      <div class="relative mx-auto w-full max-w-[640px]">
        {#if $interactionState.name === "empty"}
          <div
            class={editingDraft
              ? "max-sm:hidden [@media(max-height:500px)]:hidden"
              : undefined}
          >
            <LandingDialogue />
          </div>
        {/if}
        <Search bind:panelOpen={suggestionPanelOpen} />
        {#if !suggestionPanelOpen}
          <div class="mt-4 flex justify-center">
            <FeelingLuckyButton />
          </div>
        {/if}
      </div>
    {/if}
    <InterfaceLanguage />
  </main>
</QueryClientProvider>
