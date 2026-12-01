<script lang="ts">
  import { activeVariant } from "./variant";
  import PrototypeSwitcher from "./PrototypeSwitcher.svelte";
  import { createSearchSession } from "./searchSession.svelte";
  import { prototypeSession } from "./prototypeState.svelte";
  import AHome from "./variants/a/AHome.svelte";
  import AResults from "./variants/a/AResults.svelte";
  import ASources from "./variants/a/ASources.svelte";
  import AMeal from "./variants/a/AMeal.svelte";
  import BHome from "./variants/b/BHome.svelte";
  import BResults from "./variants/b/BResults.svelte";
  import BSources from "./variants/b/BSources.svelte";
  import BMeal from "./variants/b/BMeal.svelte";
  import CHome from "./variants/c/CHome.svelte";
  import CResults from "./variants/c/CResults.svelte";
  import CSources from "./variants/c/CSources.svelte";
  import CMeal from "./variants/c/CMeal.svelte";

  const path = window.location.pathname;
  const mealId = Number(path.match(/^\/meals\/(\d+)\/?$/)?.[1] ?? 0);
  const route =
    path === "/sources"
      ? "sources"
      : path === "/results"
        ? "results"
        : mealId > 0
          ? "meal"
          : "home";
  const foodParam = Number(
    new URLSearchParams(window.location.search).get("food") ?? "",
  );
  /** Default food that makes the results route reviewable on a direct link. */
  const DEFAULT_FOOD_ID = 1;

  const variant = $derived($activeVariant);
  const session = $derived(prototypeSession);
  const search = createSearchSession();

  $effect(() => {
    if (session.food !== undefined) {
      void session.ensureLoaded();
      return;
    }
    if (foodParam > 0) session.selectById(foodParam);
    else if (route === "results") session.selectById(DEFAULT_FOOD_ID);
  });
</script>

<svelte:head><title>obiad · redesign prototype</title></svelte:head>

{#if variant === "A"}
  {#if route === "sources"}
    <ASources />
  {:else if route === "meal"}
    <AMeal id={mealId} />
  {:else if route === "results"}
    <AResults {search} />
  {:else}
    <AHome {search} />
  {/if}
{:else if variant === "B"}
  {#if route === "sources"}
    <BSources />
  {:else if route === "meal"}
    <BMeal id={mealId} />
  {:else if route === "results"}
    <BResults {search} />
  {:else}
    <BHome {search} />
  {/if}
{:else}
  {#if route === "sources"}
    <CSources />
  {:else if route === "meal"}
    <CMeal id={mealId} />
  {:else if route === "results"}
    <CResults {search} />
  {:else}
    <CHome {search} />
  {/if}
{/if}

<PrototypeSwitcher {variant} {route} />
