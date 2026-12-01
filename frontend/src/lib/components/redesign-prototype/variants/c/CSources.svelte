<script lang="ts">
  import { foodSources } from "../../../../foodSources";
  import { recipeSources } from "../../../../recipeSources";
  import { getDictionary } from "../../../../i18n";
  import { interfaceLanguage } from "../../../../interfaceLanguage";
  import CVariantShell from "./CVariantShell.svelte";

  const dictionary = $derived(getDictionary($interfaceLanguage));
  const groups = $derived([
    {
      id: "foods",
      label: dictionary.foodsHeading(),
      rows: foodSources,
      offset: 0,
    },
    {
      id: "recipes",
      label: dictionary.recipesHeading(),
      rows: recipeSources,
      offset: foodSources.length,
    },
  ]);
  const dataCommit = import.meta.env.VITE_DATA_COMMIT;
</script>

<svelte:head
  ><title>{dictionary.dataSourcesHeading()} · obiad</title></svelte:head
>
<CVariantShell active="sources">
  <div
    class="grid items-start gap-6 lg:grid-cols-[minmax(14rem,0.28fr)_minmax(0,1fr)] lg:gap-9"
  >
    <header class="min-w-0 border-t border-white/25 pt-4 lg:sticky lg:top-20">
      <h1
        class="text-4xl leading-none font-medium tracking-[-0.075em] xl:text-5xl"
      >
        {dictionary.dataSourcesHeading()}
      </h1>
      <nav
        aria-label={dictionary.dataSourcesHeading()}
        class="mt-5 grid grid-cols-2 gap-3 text-xs lg:grid-cols-1 lg:gap-0"
      >
        {#each groups as group (group.id)}
          <a
            class="flex items-center justify-between gap-2 border-b border-white/15 py-2.5 hover:text-[#ffb86c]"
            href={"#" + group.id}
          >
            <span>{group.label}</span><span class="text-[#ffb86c]"
              >[{String(group.rows.length).padStart(2, "0")}]</span
            >
          </a>
        {/each}
      </nav>
      {#if dataCommit}
        <p class="mt-5 text-xs text-[#b3b7ba]">
          {dictionary.dataVersionLabel()}
          <a
            class="underline decoration-[#ffb86c]/50 underline-offset-2"
            href="/release.json">{dataCommit}</a
          >
        </p>
      {/if}
    </header>
    <div class="min-w-0 space-y-6">
      {#each groups as group (group.id)}
        <section id={group.id} class="scroll-mt-20">
          <h2
            class="flex items-baseline justify-between gap-2 border-y border-white/20 bg-[#181a1b] px-3 py-2.5 text-xs tracking-[0.15em] uppercase"
          >
            <span>{group.label}</span><span
              class="tracking-normal text-[#ffb86c]"
              >{String(group.rows.length).padStart(2, "0")}</span
            >
          </h2>
          <ol start={group.offset + 1}>
            {#each group.rows as [name, url], index (url)}
              <li class="border-b border-white/10">
                <a
                  href={url}
                  class="group grid grid-cols-[2ch_minmax(0,1fr)_auto] items-baseline gap-x-3 gap-y-0.5 px-2 py-2 text-xs hover:bg-[#ffb86c]/6 focus-visible:bg-[#ffb86c]/6 sm:grid-cols-[3ch_6rem_minmax(0,1.3fr)_minmax(0,1fr)_2ch] sm:px-3"
                >
                  <span
                    class="col-start-1 row-span-2 text-[10px] text-[#a2a7aa] sm:row-span-1"
                    >{String(group.offset + index + 1).padStart(2, "0")}</span
                  >
                  <span
                    class="col-start-3 row-start-1 inline-block w-fit border border-white/20 px-1.5 py-0.5 text-[9px] tracking-wide text-[#b8bdc0] uppercase sm:col-start-2"
                    >{group.label}</span
                  >
                  <span
                    class="col-start-2 row-start-1 font-medium wrap-anywhere group-hover:text-[#ffb86c] sm:col-start-3"
                    >{name}</span
                  >
                  <span
                    class="col-start-2 text-[11px] wrap-anywhere text-[#a2a7aa] sm:col-start-4"
                    >{new URL(url).hostname}</span
                  >
                  <span
                    aria-hidden="true"
                    class="hidden text-right text-[#ffb86c] sm:block">↗</span
                  >
                </a>
              </li>
            {/each}
          </ol>
        </section>
      {/each}
    </div>
  </div>
</CVariantShell>
