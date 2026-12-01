<script lang="ts">
  import type { Snippet } from "svelte";
  import PrototypeNav from "../../PrototypeNav.svelte";
  import { currentVariantHref } from "../../variant";

  let {
    active,
    children,
  }: {
    active: "home" | "results" | "sources" | "meal";
    children: Snippet;
  } = $props();
</script>

<div
  class="min-h-dvh bg-dark-background pb-32 font-ui text-dark-text-primary selection:bg-dark-primary selection:text-dark-text-on-bright [&_:focus-visible]:outline-2 [&_:focus-visible]:outline-offset-2 [&_:focus-visible]:outline-dark-primary"
>
  <header
    class="sticky top-0 z-40 h-16 border-b border-[#314032] bg-dark-background/95 backdrop-blur-md"
  >
    <div
      class="mx-auto flex h-full max-w-6xl items-center justify-between gap-2 px-3 sm:px-8 lg:px-12 max-sm:[&_nav_a]:px-2 max-sm:[&_nav_a]:text-xs max-sm:[&_nav_button]:px-1.5"
    >
      <a
        href={currentVariantHref("/")}
        class="inline-flex items-center gap-2 text-[1.65rem] leading-none font-bold tracking-[-0.085em] sm:text-3xl"
      >
        <svg
          aria-hidden="true"
          viewBox="0 0 32 32"
          class="size-6 text-dark-primary sm:size-7"
          fill="none"
        >
          <path d="M2 15h28a14 14 0 0 1-28 0Z" fill="currentColor" />
          <path
            d="M8 11c0-4 4-5 4-8m3 8c0-4 4-5 4-8m3 8c0-3 3-4 3-7"
            stroke="currentColor"
            stroke-width="2.3"
            stroke-linecap="round"
          />
        </svg>
        obiad
      </a>
      <PrototypeNav {active} />
    </div>
  </header>
  <main class="mx-auto max-w-6xl px-4 sm:px-8 lg:px-12">
    {@render children()}
  </main>
</div>
