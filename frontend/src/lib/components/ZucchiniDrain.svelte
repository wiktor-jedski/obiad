<svelte:options namespace="svg" />

<script lang="ts">
  import {
    bowl,
    ease,
    heap,
    mix,
    part,
    ribbons,
    shred,
    sieve,
    spoon,
  } from "./ZucchiniKitchen.svelte";

  let { step, progress }: { step: number; progress: number } = $props();
  const id = $props.id();
  const emptying = $derived(step === 11);
  const collect = $derived(emptying ? ease(progress, 0, 0.31) : 0);
  const glassX = $derived(mix(169, 76, collect));
  const glassY = $derived(mix(87, 90, collect));
  const glassScale = $derived(mix(1, 0.76, collect));
  const lift = $derived(
    emptying ? ease(progress, 0.31, 0.51) : ease(progress, 0.03, 0.35),
  );
  const compression = $derived(
    step === 8 ? ease(progress, 0.04, 0.92) : emptying ? 1 : 0,
  );
  const pressPhase = $derived(part(progress, 0.05, 0.9) * 3);
  const press = $derived(Math.sin(Math.PI * pressPhase) ** 2);
  const fill = $derived(
    step === 11
      ? 1
      : step === 8
        ? 0.48 + compression * 0.52
        : step === 7
          ? 0.48 * ease(progress, 0.05, 1)
          : 0,
  );

  // For a transfer the drawing first follows its vessel, then crosses its lip,
  // then falls into the next vessel. It never exists in both at once.
  const vesselX = $derived(
    emptying ? mix(glassX, 143, lift) : mix(128, 99, lift),
  );
  const vesselY = $derived(
    emptying ? mix(glassY, 40, lift) : mix(114, 38, lift),
  );
  const scale = $derived(emptying ? glassScale : mix(1, 0.8, lift));
  const tilt = $derived(lift * (emptying ? 30 : 29));
  const angle = $derived((tilt * Math.PI) / 180);
  const targetX = $derived(emptying ? 211 : 169);
  const targetY = $derived(emptying ? 124 : 87);
  const targetScale = $derived(emptying ? 0.86 : 0.9);
</script>

{#snippet glass()}
  <g transform="translate({glassX} {glassY}) scale({glassScale})">
    <ellipse cy="8" rx="76" ry="15" fill="#56767b" stroke="#b5d2d3" />
    <path
      d="M-76 8 Q-71 58 -34 77 Q0 91 34 77 Q71 58 76 8 Q0 33 -76 8Z"
      fill="#627e82"
      fill-opacity=".58"
      stroke="#aac6c7"
    />
    <clipPath id="{id}-glass"
      ><path d="M-72 8 Q-68 57 -32 74 Q0 87 32 74 Q68 57 72 8Z" /></clipPath
    >
    {#if fill > 0}
      <g clip-path="url(#{id}-glass)">
        <path
          d="M-74 {83 - 30 * fill} Q0 {68 - 30 * fill} 74 {83 -
            30 * fill} V90 H-74Z"
          fill="#a9b96b"
          stroke="none"
        />
        <ellipse
          cy={83 - 30 * fill}
          rx="73"
          ry="7"
          fill="#d1d993"
          stroke="#b2c47c"
          stroke-width="1.4"
        />
      </g>
    {/if}
    <path
      d="M-66 27 Q-61 45 -49 55 M57 37 l5 -12"
      fill="none"
      stroke="#d1e1da"
      stroke-width="2.6"
    />
  </g>
{/snippet}

{#snippet grains(t: number, batch: number)}
  {#each ribbons.slice(0, 12) as ribbon, i (ribbon)}
    {@const fall = part(t, 0.12 + i * 0.018, 0.46 + i * 0.018)}
    {#if fall > 0 && (batch === 0 || i % 2 === 0)}
      <rect
        x={mix(126 + (i % 3), 129 + ribbon.x * 0.8, fall)}
        y={mix(67, 113 + ribbon.y, fall * fall)}
        width="2.5"
        height="2.5"
        rx=".7"
        fill="#fffce3"
        stroke="#9d9d7e"
        stroke-width=".6"
      />
    {/if}
  {/each}
{/snippet}

{#if step === 5}
  {@const settle = ease(progress, 0, 0.18)}
  {@const turn = part(progress, 0.65, 0.96)}
  {@const motion = Math.sin(2 * Math.PI * turn)}
  <g
    transform="translate({mix(190, 128, settle)} {mix(
      149,
      114,
      settle,
    )}) scale({mix(0.85, 1, settle)})"
  >
    {@render bowl()}
    <g transform="rotate({6 * motion})">{@render heap()}</g>
  </g>
  {#if progress < 0.68}
    {@const measure = part(progress, 0.13, 0.66) * 2}
    {@const batch = Math.min(1, Math.floor(measure))}
    {@const dose = measure - batch}
    <g opacity={settle * (1 - ease(progress, 0.62, 0.68))}>
      <g
        transform="translate(128 63) rotate({-18 -
          55 * ease(dose, 0.02, 0.36)}) scale(.78)"
      >
        {@render spoon()}
        <path
          d="M-13 2 Q-8 -10 1 -9 Q9 -11 12 -4 Q2 1 -13 2Z"
          fill="#fbf5dc"
          opacity={1 - ease(dose, 0.12, 0.52)}
          transform="scale(1 {batch ? 0.55 : 1})"
          stroke-width="1"
        />
      </g>
      {@render grains(dose, batch)}
      {#if batch === 1}{@render grains(1, 0)}{/if}
    </g>
  {:else}
    <g
      transform="translate({128 + 29 * motion} {111 -
        8 * Math.sin(Math.PI * turn * 2) -
        36 * ease(progress, 0.91, 1)})"
      opacity={1 - ease(progress, 0.93, 1)}
    >
      {@render spoon()}
    </g>
  {/if}
{:else}
  {@render glass()}
  {#if step === 6 || emptying}
    {#if emptying}
      <g
        transform="translate({mix(
          360,
          targetX,
          collect,
        )} {targetY}) scale({targetScale})">{@render bowl()}</g
      >
    {:else}
      <g transform="translate({targetX} {targetY})">{@render sieve()}</g>
    {/if}
    <g
      transform="translate({vesselX} {vesselY -
        24 * ease(progress, 0.86, 1)}) rotate({tilt}) scale({scale})"
      opacity={1 - ease(progress, 0.88, 1)}
    >
      {#if emptying}{@render sieve()}{:else}{@render bowl()}{/if}
    </g>
    {#each ribbons as ribbon, i (ribbon)}
      {@const start =
        (emptying ? 0.5 : 0.36) +
        (1 - (ribbon.x + 48) / 96) * (emptying ? 0.2 : 0.28)}
      {@const out = part(progress, start, start + 0.11)}
      {@const fall = part(progress, start + 0.11, start + 0.28)}
      {@const localX = mix(
        ribbon.x * (emptying ? 0.9 : 1),
        emptying ? 58 : 68,
        out,
      )}
      {@const localY = mix(ribbon.y * (emptying ? 0.5 : 1), -3, out)}
      {@const x =
        vesselX + scale * (localX * Math.cos(angle) - localY * Math.sin(angle))}
      {@const y =
        vesselY + scale * (localX * Math.sin(angle) + localY * Math.cos(angle))}
      <g
        transform="translate({mix(
          x,
          targetX + targetScale * ribbon.x,
          fall,
        )} {mix(
          y,
          targetY + targetScale * ribbon.y * (emptying ? 0.64 : 1),
          fall * fall,
        )}) rotate({ribbon.angle + tilt * (1 - fall)}) scale({mix(
          scale,
          targetScale,
          fall,
        )})"
      >
        {@render shred(i)}
      </g>
    {/each}
  {:else}
    <g transform="translate(169 87)">
      {@render sieve()}
      <g
        transform="translate(0 {3 * compression +
          (step === 8 ? 2 * press : 0)}) scale(.9 {0.9 -
          0.35 * compression -
          (step === 8 ? 0.15 * press : 0)})"
      >
        {@render heap()}
      </g>
    </g>
    {#if progress > 0.04 && progress < 0.95}
      {#each [-15, 0, 14] as dx, i (dx)}
        {@const drip = (progress * (step === 7 ? 4 : 7) + i / 3) % 1}
        <path
          d="M0 -4 Q-4.6 1 -2.6 3.5 Q0 6 2.6 3 Q4 1 0 -4Z"
          transform="translate({169 + dx} {125 +
            drip * drip * (43 - 27 * fill)})"
          opacity={Math.sin(Math.PI * drip)}
          fill="#e0e6a1"
          stroke="#91a167"
          stroke-width="1"
        />
      {/each}
    {/if}
    {#if step === 7}
      {@const elapsed = ease(progress, 0.04, 0.95)}
      <g transform="translate(55 53)">
        <rect x="-5" y="-30" width="10" height="7" rx="2" fill="#a9bab9" />
        <circle r="24" fill="#ede6cd" stroke="#7c918d" stroke-width="3" />
        <path d="M0 -19 V-16 M19 0 H16 M0 19 V16 M-19 0 H-16" fill="none" />
        <path
          d="M0 -16 A16 16 0 0 1 16 0"
          fill="none"
          stroke="#ba824b"
          stroke-width="4"
          pathLength="1"
          stroke-dasharray="{elapsed} 2"
        />
        <path
          d="M0 2 V-15"
          transform="rotate({90 * elapsed})"
          fill="none"
          stroke-width="3"
        />
        <circle r="2.7" fill="#585548" />
        <text
          y="40"
          fill="#f1edd8"
          stroke="none"
          font-family="sans-serif"
          font-size="13"
          font-weight="bold"
          text-anchor="middle">15 min</text
        >
      </g>
    {:else}
      <g
        transform="translate({147 + 37 * part(progress, 0.04, 0.91)} {52 +
          29 * ease(progress, 0, 0.13) +
          10 * press -
          36 * ease(progress, 0.87, 1)}) rotate(-4)"
      >
        {@render spoon()}
        <path
          d="M-13 4 Q-1 -6 12 -5"
          fill="none"
          stroke="#f6f5e7"
          stroke-width="2"
        />
      </g>
    {/if}
  {/if}
{/if}
