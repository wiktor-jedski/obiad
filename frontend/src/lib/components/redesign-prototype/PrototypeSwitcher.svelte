<script lang="ts">
  import { VARIANTS, cycleActiveVariant, type VariantKey } from "./variant";

  let {
    variant,
    route,
  }: {
    variant: VariantKey;
    route: string;
  } = $props();

  const current = $derived(
    VARIANTS.find((entry) => entry.key === variant) ?? VARIANTS[0],
  );

  function onKeydown(event: KeyboardEvent): void {
    if (event.key !== "ArrowLeft" && event.key !== "ArrowRight") return;
    const target = event.target;
    if (
      target instanceof HTMLInputElement ||
      target instanceof HTMLTextAreaElement ||
      target instanceof HTMLSelectElement ||
      (target instanceof HTMLElement && target.isContentEditable)
    ) {
      return;
    }
    event.preventDefault();
    cycleActiveVariant(event.key === "ArrowRight" ? 1 : -1);
  }
</script>

<svelte:window onkeydown={onKeydown} />

<div
  data-prototype-switcher
  class="pointer-events-none fixed inset-x-0 bottom-0 z-50 flex justify-center px-3 pb-3"
>
  <div
    class="pointer-events-auto flex items-center gap-1 rounded-full border border-white/15 bg-black/90 px-2 py-1 shadow-2xl shadow-black/60 backdrop-blur"
  >
    <button
      type="button"
      aria-label="Previous design candidate"
      class="flex size-9 items-center justify-center rounded-full text-lg text-white/80 transition-colors hover:bg-white/15 hover:text-white focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-white"
      onclick={() => cycleActiveVariant(-1)}
    >
      ‹
    </button>
    <span class="px-1 font-data text-xs whitespace-nowrap text-white/90">
      <span class="text-white/50">{current.key}</span>
      <span class="mx-1 text-white/30">·</span>
      {current.name}
      <span class="mx-1 text-white/30">·</span>
      <span class="text-white/50">{route}</span>
    </span>
    <button
      type="button"
      aria-label="Next design candidate"
      class="flex size-9 items-center justify-center rounded-full text-lg text-white/80 transition-colors hover:bg-white/15 hover:text-white focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-white"
      onclick={() => cycleActiveVariant(1)}
    >
      ›
    </button>
  </div>
</div>
