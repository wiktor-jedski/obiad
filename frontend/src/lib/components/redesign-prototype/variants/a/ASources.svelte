<script lang="ts">
  import { foodSources } from "../../../../foodSources";
  import { getDictionary } from "../../../../i18n";
  import { interfaceLanguage } from "../../../../interfaceLanguage";
  import { recipeSources } from "../../../../recipeSources";
  import AVariantShell from "./AVariantShell.svelte";

  const dictionary = $derived(getDictionary($interfaceLanguage));
  const dataVersion = import.meta.env.VITE_DATA_COMMIT;
</script>

<svelte:head
  ><title>{dictionary.dataSourcesHeading()} · obiad</title></svelte:head
>

{#snippet sourceGroup(
  title: string,
  links: readonly (readonly [string, string])[],
)}
  <section
    class="border-t border-[#344036] py-7 sm:py-9 lg:grid lg:grid-cols-[12rem_1fr] lg:gap-8"
  >
    <h2
      class="mb-5 flex items-baseline gap-2 text-2xl font-semibold tracking-[-0.045em] sm:text-3xl"
    >
      {title}<span
        class="font-data text-sm font-normal tracking-normal text-dark-secondary"
        >{links.length}</span
      >
    </h2>
    <ul class="grid gap-2 sm:grid-cols-2 sm:gap-3">
      {#each links as [name, url] (url)}
        <li class="min-w-0">
          <a
            href={url}
            class="group flex h-full items-center justify-between gap-3 rounded-2xl border border-[#354236] bg-dark-surface px-4 py-4 hover:border-[#69836e] hover:bg-[#202c22] sm:px-5"
          >
            <span class="min-w-0"
              ><span
                class="block font-semibold tracking-tight wrap-anywhere sm:text-lg"
                >{name}</span
              ><span class="mt-1 block font-data text-xs text-[#b3c2b3]"
                >{new URL(url).hostname}</span
              ></span
            >
            <svg
              aria-hidden="true"
              viewBox="0 0 20 20"
              fill="none"
              class="size-4 shrink-0 text-[#9caf9e] group-hover:text-dark-secondary"
              stroke="currentColor"
              stroke-width="1.5"><path d="m4 16 11-11M5 5h10v10" /></svg
            >
          </a>
        </li>
      {/each}
    </ul>
  </section>
{/snippet}

<AVariantShell active="sources">
  <h1
    class="py-10 text-5xl leading-none font-semibold tracking-[-0.065em] sm:py-16 sm:text-7xl"
  >
    {dictionary.dataSourcesHeading()}
  </h1>
  {@render sourceGroup(dictionary.foodsHeading(), foodSources)}
  {@render sourceGroup(dictionary.recipesHeading(), recipeSources)}
  {#if dataVersion}
    <p
      class="flex flex-wrap gap-2 border-t border-[#344036] pt-5 text-sm text-dark-text-muted"
    >
      {dictionary.dataVersionLabel()}
      <a
        href="/release.json"
        class="min-w-0 font-data text-dark-secondary underline decoration-dark-secondary/40 underline-offset-4 wrap-anywhere"
        >{dataVersion}</a
      >
    </p>
  {/if}
</AVariantShell>
