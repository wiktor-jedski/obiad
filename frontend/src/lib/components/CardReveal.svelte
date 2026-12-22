<script lang="ts">
  import type { Snippet } from "svelte";

  let {
    ready,
    label,
    children,
  }: {
    ready: boolean;
    label: string;
    children?: Snippet;
  } = $props();

  let painted = $state(false);
  let finished = $state(false);
  let reducedMotion = $state(false);
  const started = $derived(ready && (painted || reducedMotion));
  const shown = $derived(started && (finished || reducedMotion));

  // Cached images still need a painted reverse before the flip starts.
  $effect(() => {
    let frame = requestAnimationFrame(() => {
      frame = requestAnimationFrame(() => {
        painted = true;
      });
    });
    return () => cancelAnimationFrame(frame);
  });

  $effect(() => {
    const media = matchMedia("(prefers-reduced-motion: reduce)");
    reducedMotion = media.matches;
    const update = () => {
      reducedMotion = media.matches;
    };
    media.addEventListener("change", update);
    return () => media.removeEventListener("change", update);
  });

  $effect(() => {
    if (!ready) finished = false;
    else if (reducedMotion) finished = true;
  });

  function finish(event: TransitionEvent): void {
    if (
      event.target === event.currentTarget &&
      event.propertyName === "transform" &&
      started
    ) {
      finished = true;
    }
  }
</script>

<div
  data-card-reveal
  data-card-reveal-state={shown ? "shown" : started ? "revealing" : "waiting"}
  data-started={started}
  data-shown={shown}
  aria-busy={!shown}
  class="card-reveal"
>
  <div data-card-flip class="surface" ontransitionend={finish}>
    <div class="front" inert={!shown} aria-hidden={!shown}>
      {#if children}
        {@render children()}
      {:else}
        <div class="loading-card-space"></div>
      {/if}
    </div>
    {#if !shown}
      <div aria-hidden="true" class="back">
        <svg
          viewBox="0 0 100 90"
          class="w-[min(46%,112px)] text-dark-secondary"
          fill="none"
          stroke="currentColor"
          stroke-width="3.5"
          stroke-linejoin="round"
          stroke-linecap="round"
        >
          <path d="M10 45H90C88 63 77 76 63 81H37C23 76 12 63 10 45Z" />
          {#each [34, 50, 66] as x, index (x)}
            <g transform="translate({x} 31)">
              <path
                class="steam"
                style:animation-delay="{-index * 0.6}s"
                d="M0 0C-9 -8 9 -10 0 -18"
              />
            </g>
          {/each}
        </svg>
      </div>
    {/if}
  </div>
  {#if !shown}<span class="sr-only">{label}</span>{/if}
</div>

<style>
  .card-reveal {
    --flip-axis: 0, 1, 0;
    position: relative;
    min-width: 0;
    border-radius: 28px;
    perspective: 4000px;
  }
  .surface {
    position: relative;
    border-radius: inherit;
    transform-style: preserve-3d;
    transform: rotate3d(var(--flip-axis), 180deg);
  }
  .front {
    position: relative;
    z-index: 0;
    border-radius: inherit;
    backface-visibility: hidden;
  }
  .back {
    position: absolute;
    inset: 0;
    display: flex;
    align-items: center;
    justify-content: center;
    border: 1px solid
      color-mix(in srgb, var(--color-dark-secondary) 25%, transparent);
    border-radius: inherit;
    background-color: var(--color-dark-surface);
    transform: rotate3d(var(--flip-axis), 180deg);
    backface-visibility: hidden;
  }
  [data-started="true"] .surface {
    transform: rotate3d(var(--flip-axis), 0deg);
    transition: transform 800ms cubic-bezier(0.22, 0.7, 0.2, 1);
  }
  @media (prefers-reduced-motion: no-preference) {
    .steam {
      animation: steam 1.8s ease-in-out infinite;
    }
  }
  @keyframes steam {
    0% {
      opacity: 0;
      transform: translateY(5px);
    }
    42% {
      opacity: 0.9;
    }
    100% {
      opacity: 0;
      transform: translateY(-9px);
    }
  }
  @media (min-width: 640px) {
    .card-reveal {
      --flip-axis: 1, 0, 0;
    }
  }
  @media (prefers-reduced-motion: reduce) {
    [data-started="true"] .surface {
      transition: none;
    }
  }
</style>
