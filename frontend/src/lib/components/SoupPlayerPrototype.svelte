<script lang="ts">
  import SoupPrepPrototype from "./SoupPrepPrototype.svelte";
  import SoupPotPrototype from "./SoupPotPrototype.svelte";
  import SoupFinishPrototype from "./SoupFinishPrototype.svelte";
  import { soupCues } from "./soupCuesPrototype";

  let {
    variant,
    step,
    caption,
    total,
    reduced,
    onstep,
  }: {
    variant: "A" | "B" | "C";
    step: number;
    caption: string;
    total: number;
    reduced: boolean;
    onstep: (step: number) => void;
  } = $props();
  const actionMs = 4200;
  const cueMs = 1050;
  const fadeMs = 450;
  let surface: HTMLDivElement;
  let progress = $state(0);
  let showCue = $state(false);
  const cue = $derived(soupCues[step - 1]);
  const compare = $derived(variant === "B" || reduced);

  $effect(() => {
    const annotated = variant === "C";
    const [at] = cue;
    if (reduced) {
      progress = 1;
      showCue = annotated;
      return;
    }
    const pauseAt = at * actionMs;
    const duration = actionMs + (annotated ? cueMs : 0);
    const fadeStart = duration + 1000;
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
      const action = time >= rewind ? 0 : Math.min(time, duration);
      showCue = annotated && action >= pauseAt && action < pauseAt + cueMs;
      const movingTime =
        action -
        (annotated ? Math.min(cueMs, Math.max(0, action - pauseAt)) : 0);
      progress = Math.min(1, movingTime / actionMs);
      frame = requestAnimationFrame(draw);
    }
    draw();
    return () => {
      cancelAnimationFrame(frame);
      clock.cancel();
    };
  });
</script>

{#snippet scene(p: number)}
  {#if step <= 3}<SoupPrepPrototype {step} progress={p} />
  {:else if step <= 10}<SoupPotPrototype {step} progress={p} />
  {:else}<SoupFinishPrototype {step} progress={p} />{/if}
{/snippet}

<figure>
  <div
    class="relative isolate overflow-hidden rounded-xl border-2 border-dark-secondary/60 bg-[#303236] text-dark-text-primary"
  >
    <div
      class="mx-auto flex min-h-44 max-w-2xl flex-col items-center justify-center px-10 py-3 sm:min-h-64"
      role="img"
      aria-label={caption}
    >
      <div
        class="flex w-full flex-col items-center justify-center gap-1 sm:flex-row sm:gap-3"
      >
        {#if compare}
          <div
            class="flex w-auto shrink-0 items-center gap-1 rounded-lg border border-white/25 bg-[#26282b] px-2 py-1 text-center sm:block sm:w-[38%]"
          >
            <span
              class="font-mono text-[10px] font-bold tracking-wider sm:text-xs"
              >BEFORE</span
            >
            <svg
              viewBox="12 10 296 180"
              aria-hidden="true"
              class="w-20 sm:w-full">{@render scene(0)}</svg
            >
          </div>
          <span
            aria-hidden="true"
            class="rotate-90 text-xl font-bold leading-none text-dark-secondary sm:rotate-0"
            >→</span
          >
        {/if}
        <div class="w-full min-w-0 text-center sm:flex-1">
          {#if compare}<span
              class="font-mono text-[10px] font-bold tracking-wider sm:text-xs"
              >{reduced ? "RESULT" : "ACTION"}</span
            >{/if}
          <div bind:this={surface} class="mx-auto max-w-[28rem]">
            <svg viewBox="0 0 320 200" aria-hidden="true" class="block w-full">
              {@render scene(progress)}
              {#if showCue}
                <defs
                  ><marker
                    id="soup-guide-arrow"
                    viewBox="0 0 10 10"
                    refX="8"
                    refY="5"
                    markerWidth="3"
                    markerHeight="3"
                    orient="auto"
                    ><path d="M0 0 10 5 0 10Z" fill="#904820" /></marker
                  ></defs
                >
                <path
                  d={cue[1]}
                  fill="none"
                  stroke="#fff8e9"
                  stroke-width="7"
                  stroke-linecap="round"
                />
                <path
                  d={cue[1]}
                  fill="none"
                  stroke="#904820"
                  stroke-width="3"
                  stroke-linecap="round"
                  stroke-dasharray="4 4"
                  marker-end="url(#soup-guide-arrow)"
                />
              {/if}
            </svg>
          </div>
        </div>
      </div>
      {#if variant === "C"}<div
          class="mt-1 rounded border-l-4 border-dark-accent bg-[#26282b] px-3 py-1 text-center text-sm font-semibold"
        >
          {cue[2]}
        </div>{/if}
    </div>
    {#if step > 1}<button
        type="button"
        aria-label="Previous recipe step"
        onclick={() => onstep(step - 1)}
        class="absolute top-1/2 left-0.5 size-10 -translate-y-1/2 cursor-pointer rounded-full text-2xl font-bold hover:bg-white/10"
        >‹</button
      >{/if}
    {#if step < total}<button
        type="button"
        aria-label="Next recipe step"
        onclick={() => onstep(step + 1)}
        class="absolute top-1/2 right-0.5 size-10 -translate-y-1/2 cursor-pointer rounded-full text-2xl font-bold hover:bg-white/10"
        >›</button
      >{/if}
  </div>
  <figcaption
    aria-live="polite"
    class="mx-auto mt-3 max-w-prose text-center text-lg font-semibold"
  >
    {caption}
  </figcaption>
</figure>
