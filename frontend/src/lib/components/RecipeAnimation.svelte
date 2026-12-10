<script lang="ts">
  import type { Component } from "svelte";
  import { MediaQuery } from "svelte/reactivity";
  import type { Messages } from "../i18n";

  let {
    Scene,
    step,
    dictionary,
  }: {
    Scene: Component<{ step: number; progress: number }>;
    step: number;
    dictionary: Messages;
  } = $props();
  const reduced = new MediaQuery("prefers-reduced-motion: reduce");
  const actionMs = 4200;
  const fadeMs = 450;
  let surface = $state<HTMLDivElement>();
  let progress = $state(0);

  $effect(() => {
    if (reduced.current || !surface) return;
    const fadeStart = actionMs + 1000;
    const rewind = fadeStart + fadeMs;
    const cycle = rewind + fadeMs;
    const clock = surface.animate(
      [
        { opacity: 1, offset: 0 },
        { opacity: 1, offset: fadeStart / cycle },
        { opacity: 0, offset: rewind / cycle },
        { opacity: 1, offset: 1 },
      ],
      { duration: cycle, iterations: Infinity },
    );
    let frame = 0;
    function draw() {
      const elapsed = Number(clock.currentTime ?? 0);
      const time = elapsed % cycle;
      progress = time >= rewind ? 0 : Math.min(1, time / actionMs);
      frame = requestAnimationFrame(draw);
    }
    draw();
    return () => {
      cancelAnimationFrame(frame);
      clock.cancel();
    };
  });
</script>

<div
  aria-hidden="true"
  class="flex w-full flex-col items-center justify-center gap-1 sm:flex-row sm:gap-3"
>
  {#if reduced.current}
    <div
      class="flex shrink-0 items-center gap-1 rounded-lg border border-white/25 bg-[#26282b] px-2 py-1 text-center sm:block sm:w-[38%]"
    >
      <span class="font-mono text-xs font-bold">{dictionary.beforeStep()}</span>
      <svg viewBox="0 0 320 200" class="w-20 sm:w-full"
        ><Scene {step} progress={0} /></svg
      >
    </div>
    <span class="rotate-90 text-xl font-bold text-dark-secondary sm:rotate-0"
      >→</span
    >
  {/if}
  <div class="w-full min-w-0 sm:flex-1">
    {#if reduced.current}<span class="font-mono text-xs font-bold"
        >{dictionary.stepResult()}</span
      >{/if}
    <div bind:this={surface} class="mx-auto max-w-[28rem]">
      <svg viewBox="0 0 320 200" class="block w-full"
        ><Scene {step} progress={reduced.current ? 1 : progress} /></svg
      >
    </div>
  </div>
</div>
