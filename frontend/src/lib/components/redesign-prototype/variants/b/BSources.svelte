<script lang="ts">
  import { foodSources } from "../../../../foodSources";
  import { getDictionary } from "../../../../i18n";
  import { interfaceLanguage } from "../../../../interfaceLanguage";
  import { recipeSources } from "../../../../recipeSources";
  import BVariantShell from "./BVariantShell.svelte";

  const dictionary = $derived(getDictionary($interfaceLanguage));
  const commit = import.meta.env.VITE_DATA_COMMIT;
  const foods = [...foodSources].sort(([a], [b]) => a.localeCompare(b, "pl"));
</script>

{#snippet indexSection(
  id: string,
  title: string,
  links: readonly (readonly [string, string])[],
  offset: number,
)}
  <section
    {id}
    aria-labelledby={`${id}-heading`}
    class="scroll-mt-5 border-t-[3px] border-current"
  >
    <h2
      id={`${id}-heading`}
      class="flex items-baseline justify-between gap-3 border-b border-[#181711]/40 py-3 font-data text-sm font-semibold tracking-[0.12em] uppercase text-[#923b28]"
    >
      {title}<span aria-hidden="true" class="font-normal"
        >{String(offset + 1).padStart(2, "0")}–{String(
          offset + links.length,
        ).padStart(2, "0")}</span
      >
    </h2>
    <ol start={offset + 1}>
      {#each links as [name, url], index (url)}
        <li class="border-b border-[#181711]/20">
          <a
            href={url}
            class="group grid grid-cols-[minmax(0,1fr)_auto] items-baseline gap-x-3 py-3 hover:text-[#923b28] sm:grid-cols-[minmax(0,1.3fr)_minmax(0,1fr)_auto] sm:py-4"
          >
            <span
              class="min-w-0 font-nutrition text-2xl leading-tight tracking-tight wrap-anywhere group-hover:underline sm:text-3xl"
              >{name}</span
            >
            <span
              class="col-start-1 row-start-2 min-w-0 font-data text-[0.68rem] text-[#61594c] wrap-anywhere sm:col-start-2 sm:row-start-1 sm:text-right"
              >{new URL(url).hostname.replace(/^www\./, "")}</span
            >
            <span
              aria-hidden="true"
              class="col-start-2 row-start-1 self-center font-nutrition text-xl tabular-nums italic text-[#923b28] sm:col-start-3"
              >{String(offset + index + 1).padStart(2, "0")}</span
            >
          </a>
        </li>
      {/each}
    </ol>
  </section>
{/snippet}

<BVariantShell active="sources">
  <div
    class="grid gap-8 pt-8 sm:pt-12 lg:grid-cols-[minmax(0,1fr)_minmax(0,2fr)] lg:gap-16"
  >
    <div>
      <h1
        class="font-nutrition text-6xl leading-none tracking-[-0.06em] sm:text-7xl"
      >
        {dictionary.dataSourcesHeading()}
      </h1>
      <nav
        aria-label={dictionary.dataSourcesHeading()}
        class="mt-5 flex flex-wrap gap-x-5 gap-y-2 lg:mt-8 lg:block lg:max-w-64"
      >
        {#each [["foods", dictionary.foodsHeading(), foodSources.length], ["recipes", dictionary.recipesHeading(), recipeSources.length]] as [id, label, count] (id)}
          <a
            class="flex items-baseline gap-2 border-b border-[#181711]/25 py-1 font-nutrition text-xl hover:text-[#923b28] lg:justify-between"
            href={`#${id}`}
            ><span>{label}</span><small class="font-data text-xs text-[#61594c]"
              >{count}</small
            ></a
          >
        {/each}
      </nav>
    </div>
    <div class="min-w-0 space-y-9 sm:space-y-12">
      {@render indexSection("foods", dictionary.foodsHeading(), foods, 0)}
      {@render indexSection(
        "recipes",
        dictionary.recipesHeading(),
        recipeSources,
        foods.length,
      )}
      {#if commit}<p class="font-data text-xs text-[#61594c]">
          {dictionary.dataVersionLabel()}
          <a href="/release.json" class="text-[#923b28] underline wrap-anywhere"
            >{commit}</a
          >
        </p>{/if}
    </div>
  </div>
</BVariantShell>
