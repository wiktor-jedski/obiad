<svelte:options namespace="svg" />

<script module lang="ts">
  import { sites } from "./MejadraKitchen.svelte";
  import { mince } from "./CabbageRollFood.svelte";
  import { mix } from "./ZucchiniKitchen.svelte";

  export const cabbage = sites(33);
  export const porkBeef = sites(32);
  export const beans = sites(13);
  export const cheese = sites(54).sort((a, b) => a.x - b.x);
  export const filling = [
    ...cabbage.map((s) => ({ ...s, kind: "cabbage" as const })),
    ...porkBeef.map((s) => ({ ...s, x: -s.x, y: -s.y, kind: "meat" as const })),
    ...beans.map((s) => ({ ...s, kind: "bean" as const })),
  ].sort((a, b) => a.y - b.y);
  export type Piece = (typeof filling)[number];
  export { ribbon, kidney, piece, packed, eggSurface };
</script>

{#snippet ribbon(i: number, softened = 0)}
  <g
    transform="scale({0.78 + (i % 5) * 0.07} {1 - 0.16 * softened})"
    stroke-width=".9"
  >
    <path
      d="M-15 2 Q-12 -2 -8 -2 L-5 -.7 Q0 2 4 -2 Q7 -5 11 -3 L15 -4 L13 -.6 Q9 -.3 7 -.7 Q5 -.8 2 1.9 Q-2 5 -7 2 Q-10 .7 -13 4Z"
      fill={["#9aba74", "#c4d991", "#83a65f"][i % 3]}
      stroke="#67864d"
    />
    <path d="M-11 1 Q-8 -1 -4 1 T4 0" fill="none" stroke="#e1e9b5" />
  </g>
{/snippet}

{#snippet kidney()}
  <path
    d="M-6 -1 Q-5 -6 0 -6 Q6 -6 7 -2 Q9 3 4 5 Q1 7 -1 4 Q-2 2 -4 2 Q-7 2 -6 -1Z"
    fill="#9f4843"
    stroke="#693937"
    stroke-width="1.25"
  />
  <path d="M-3 -2 Q0 -5 3 -3" fill="none" stroke="#d98873" stroke-width="1.3" />
{/snippet}

{#snippet piece(s: Piece)}
  {#if s.kind === "cabbage"}{@render ribbon(
      s.i,
      1,
    )}{:else if s.kind === "meat"}{@render mince(
      1,
    )}{:else}{@render kidney()}{/if}
{/snippet}

{#snippet packed()}
  <ellipse rx="91" ry="29" fill="#b5a274" stroke="#99865d" stroke-width="1.2" />
  {#each filling as s (s.kind + s.i)}
    <g
      transform="translate({81 * s.x} {24 * s.y}) rotate({s.angle *
        0.65}) scale(.9)">{@render piece(s)}</g
    >
  {/each}
{/snippet}

{#snippet eggSurface(level: number, beaten = 1)}
  {#if level > 0}
    <g transform="scale({Math.sqrt(level)})">
      <ellipse
        rx="61"
        ry="12.5"
        fill={`hsl(${mix(48, 42, beaten)} ${mix(44, 81, beaten)}% ${mix(81, 64, beaten)}%)`}
        stroke="#bf9e5e"
        stroke-width="1.2"
      />
      <path
        d="M-49 1 q6 -5 17 -5 M28 5 q9 -1 14 -4"
        stroke="#fff0c1"
        stroke-width="1.6"
        fill="none"
      />
    </g>
  {/if}
{/snippet}
