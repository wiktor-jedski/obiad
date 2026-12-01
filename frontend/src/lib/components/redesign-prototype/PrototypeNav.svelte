<script lang="ts">
  import { getDictionary } from "../../i18n";
  import { interfaceLanguage } from "../../interfaceLanguage";
  import { currentVariantHref } from "./variant";
  import PrototypeLanguage from "./PrototypeLanguage.svelte";

  let {
    active,
    tone = "dark",
  }: {
    active: "home" | "results" | "sources" | "meal";
    tone?: "dark" | "light";
  } = $props();

  const dictionary = $derived(getDictionary($interfaceLanguage));

  const links = $derived([
    {
      key: "home",
      label: dictionary.searchLabel(),
      href: currentVariantHref("/"),
    },
    {
      key: "sources",
      label: dictionary.dataSourcesHeading(),
      href: currentVariantHref("/sources"),
    },
  ] as const);
</script>

<nav
  aria-label={dictionary.navigationLabel()}
  class="flex items-center gap-1 {tone === 'light'
    ? 'text-[#1b1a17]'
    : 'text-dark-text-primary'}"
>
  {#each links as link (link.key)}
    <a
      href={link.href}
      aria-current={active === link.key ? "page" : undefined}
      class="rounded-full px-3 py-2 text-sm transition-colors duration-200 {active ===
      link.key
        ? tone === 'light'
          ? 'bg-[#1b1a17] text-[#f6f3ec]'
          : 'bg-dark-primary text-dark-text-on-bright'
        : tone === 'light'
          ? 'hover:bg-[#1b1a17]/10'
          : 'hover:bg-dark-primary/15'}"
    >
      {link.label}
    </a>
  {/each}
  <PrototypeLanguage />
</nav>
