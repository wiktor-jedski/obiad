<script lang="ts">
  let {
    variant,
    onchange,
  }: { variant: "A" | "B" | "C"; onchange: (value: "A" | "B" | "C") => void } =
    $props();
  const variants = ["A", "B", "C"] as const;
  const names = {
    A: "Action only",
    B: "Before and after",
    C: "Annotated action",
  };

  function move(by: number) {
    const next =
      variants[
        (variants.indexOf(variant) + by + variants.length) % variants.length
      ];
    const url = new URL(window.location.href);
    url.searchParams.set("variant", next);
    history.replaceState(history.state, "", url);
    onchange(next);
  }

  function keydown(event: KeyboardEvent) {
    if (
      event.defaultPrevented ||
      event.altKey ||
      event.ctrlKey ||
      event.metaKey ||
      event.shiftKey ||
      (event.target instanceof Element &&
        event.target.closest(
          "input, textarea, select, [contenteditable]:not([contenteditable=false])",
        ))
    )
      return;
    if (event.key === "ArrowLeft" || event.key === "ArrowRight") {
      event.preventDefault();
      move(event.key === "ArrowLeft" ? -1 : 1);
    }
  }
</script>

<svelte:window onkeydown={keydown} />
<nav
  aria-label="Prototype variants"
  class="fixed bottom-3 left-1/2 z-40 flex -translate-x-1/2 items-center rounded-full border border-dark-secondary bg-dark-background px-1 text-dark-text-primary shadow-lg"
>
  <button
    type="button"
    class="size-11 cursor-pointer rounded-full text-lg text-dark-primary"
    aria-label="Previous prototype variant"
    onclick={() => move(-1)}>←</button
  >
  <span class="min-w-36 text-center" aria-live="polite">
    <span
      class="block font-mono text-[10px] tracking-widest text-dark-secondary"
      >PROTOTYPE · {variant}/C</span
    >
    <span class="block text-sm font-semibold">{names[variant]}</span>
  </span>
  <button
    type="button"
    class="size-11 cursor-pointer rounded-full text-lg text-dark-primary"
    aria-label="Next prototype variant"
    onclick={() => move(1)}>→</button
  >
</nav>
