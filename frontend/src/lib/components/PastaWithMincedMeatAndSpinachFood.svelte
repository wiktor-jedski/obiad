<svelte:options namespace="svg" />

<script module lang="ts">
  import { sites } from "./MejadraKitchen.svelte";
  import { mince } from "./CabbageRollFood.svelte";
  import { garlicMash } from "./PaprikaCreamPorkStewFood.svelte";
  import { onionDie, ease, mix, part } from "./ZucchiniKitchen.svelte";

  export { penne, shavings, morsel };
  export const tubes = sites(27);
  export const strands = sites(38);
  const counts = {
    onion: 24,
    meat: 48,
    garlic: 8,
    spinach: 33,
    pasta: tubes.length,
    cheese: strands.length,
  };
  export type Kind = keyof typeof counts;
  // SAFETY: Kind is the key union of the local counts literal enumerated here.
  const kinds = Object.keys(counts) as Kind[];
  export const filling = kinds
    .flatMap((kind, j) =>
      sites(counts[kind]).map((s) => {
        const a = 1.27 * j;
        return {
          ...s,
          kind,
          key: kind + s.i,
          x: s.x * Math.cos(a) - s.y * Math.sin(a),
          y: s.x * Math.sin(a) + s.y * Math.cos(a),
          order: s.i / (counts[kind] - 1),
        };
      }),
    )
    .sort((a, b) => a.y - b.y);
  export type Bite = (typeof filling)[number];

  // A transfer pivots at the lip. The food slides along the dish before becoming airborne.
  export function feedPose(
    t: number,
    lipX: number,
    lipY: number,
    rim: number,
    x: number,
    y: number,
    order: number,
    destX: number,
    destY: number,
  ) {
    const release = 0.24 + order * 0.36,
      slip = ease(t, release - 0.17, release),
      fall = part(t, release, release + 0.19);
    const angle = ease(t, 0.04, 0.24) * 0.61;
    const dx = (-rim + x * rim * 0.76) * (1 - slip),
      dy = y * rim * 0.22 * (1 - slip);
    return `translate(${mix(lipX + dx * Math.cos(angle) - dy * Math.sin(angle), destX, fall)} ${mix(lipY + dx * Math.sin(angle) + dy * Math.cos(angle), destY, fall * fall)})`;
  }
  export function tipPose(
    t: number,
    x: number,
    y: number,
    rim: number,
    baseRadius: number,
  ) {
    const leave = ease(t, 0.81, 1);
    return `translate(${x - 145 * leave} ${y - 52 * leave}) rotate(${35 * ease(t, 0.04, 0.24)}) translate(${-rim} 0) scale(${rim / baseRadius})`;
  }
</script>

{#snippet penne(soft: number, melted = 0)}
  <g
    transform="scale({0.82 + 0.18 * soft} {0.78 + 0.22 * soft})"
    stroke-width="1.15"
  >
    <path
      d="M-14 3 Q-12 -.4 -8 -4 L13 -5 Q15 -5.3 14.5 -3 Q13 .2 9 3.3 L-12 5.3 Q-15 5.5 -14 3Z"
      fill={soft > 0.45 ? "#edbd6b" : "#dfa644"}
      stroke="#aa7639"
    />
    <path
      d="M-10.5 2 L8.6 .1 M-8.8 -.1 L10.5 -2.1"
      fill="none"
      stroke="#ffe2a0"
      stroke-width="1"
    />
    <ellipse
      cx="11.5"
      cy="-1.6"
      rx="4.7"
      ry="1.9"
      transform="rotate(-47 11.5 -1.6)"
      fill="#9a622e"
      stroke="#ffda87"
    />
    {#if melted > 0}
      <path
        d="M-12 1 q2 -4 7 -4 q4 1 7 -1 l7 -.3 -2 2.8 Q5 1 2 1 q-2 0 -3 2.4 q-.9 2.4 -2.6 .8 L-5 2.3 q-3 -1.5 -6 .5Z"
        fill="#fff5d9"
        stroke="#cfb887"
        stroke-width=".75"
        opacity={melted}
      />
    {/if}
  </g>
{/snippet}

{#snippet shavings(i: number)}
  <g transform="rotate({(i % 3) * 13 - 13})" fill="none">
    <path d="M-6 2 q3 -.2 4 -2.2 t7 -2" stroke="#c6b78a" stroke-width="3.4" />
    <path d="M-6 1.5 q3 -.2 4 -2.2 t7 -2" stroke="#fff3d4" stroke-width="2.3" />
  </g>
{/snippet}

{#snippet morsel(kind: Kind, i: number, cooked: number, melt = 0)}
  {#if kind === "onion"}
    <g transform="scale(.86)" opacity={1 - 0.42 * cooked}
      >{@render onionDie()}</g
    >
  {:else if kind === "meat"}
    <g transform="scale({0.84 + (i % 4) * 0.09})">{@render mince(cooked)}</g>
  {:else if kind === "garlic"}
    <g transform="scale(.46)">{@render garlicMash()}</g>
  {:else if kind === "spinach"}
    <g
      transform="scale({1.14 - 0.35 * cooked} {1.13 - 0.49 * cooked})"
      fill={`hsl(${96 + 12 * cooked} 35% ${49 - 18 * cooked + (i % 3) * 2}%)`}
      stroke="#486d3e"
      stroke-width=".9"
    >
      <path
        d="M-9 -3 l4 -.8 1.2 4.1 -4.5 .2Z M-1 -4.5 l6.3 .8 -1.6 3.4 -4.6 .5Z M-4 2.3 l4.4 -.8 1.8 3.3 -5.5 .6Z M3.1 1.2 l4.4 -2 1.8 3.5 -4.5 2Z"
      />
      <path d="m-7.5 -2 1 1.3 M.5 -2.4 l1.6 .2" fill="none" stroke="#a1be73" />
    </g>
  {:else if kind === "pasta"}{@render penne(cooked, melt)}
  {:else if kind === "cheese"}{@render shavings(i)}{/if}
{/snippet}
