<svelte:options namespace="svg" />

<script module lang="ts">
  import { defs, portion } from "./BrownStewChickenFood.svelte";
  import { pot } from "./OssobucoFood.svelte";
  import { rice, cover } from "./BeefMandiFood.svelte";
  import { timer } from "./KitchenTimer.svelte";
  export { definitions, chicken, flock, ricePot, minutes };
  // Leave the middle free for the foil cup. The thick front breast is also the probe site.
  export const pieces = [
    { x: 111, y: 87, a: -16 },
    { x: 195, y: 81, a: 8 },
    { x: 134, y: 78, a: -5 },
    { x: 217, y: 98, a: 7 },
    { x: 126, y: 105, a: -12 },
    { x: 177, y: 105, a: 9 },
  ];
</script>

{#snippet definitions(id: string)}
  {@render defs(id)}
  <defs>
    <filter id="{id}-turmeric" color-interpolation-filters="sRGB">
      <feComponentTransfer
        ><feFuncR type="linear" slope="1.01" intercept=".025" /><feFuncG
          type="linear"
          slope=".94"
          intercept=".002"
        /><feFuncB
          type="linear"
          slope=".34"
          intercept=".005"
        /></feComponentTransfer
      >
    </filter>
    {#each pieces as _, i (i)}<g id="{id}-raw-piece-{i}"
        >{@render portion(id, i)}</g
      >{/each}
  </defs>
{/snippet}
{#snippet chicken(id: string, i: number, season: number, brown: number)}
  {#if season < 1}<use href="#{id}-raw-piece-{i}" />{/if}
  {#if season > 0}<g opacity={season} filter="url(#{id}-turmeric)"
      >{@render portion(id, i, brown)}</g
    >{/if}
  {#if season > 0}<g
      opacity={season * (1 - 0.4 * brown)}
      stroke-linecap="round"
    >
      <path
        d="m-15 -4 1.7 -.8 m7 5 1 -.5 m7 -4 1.8 .4 m-16 7 1.5 -.3"
        stroke="#c0872e"
        stroke-width="1.6"
      />
      <path
        d="m-11 -7 2 -.6 m-.6 8.5 2 -.5 m9 -4 1 -.4"
        stroke="#fce9ac"
        stroke-width="1.2"
      />
    </g>{/if}
{/snippet}
{#snippet flock(id: string, brown: number)}
  {#each pieces as s, i (s)}<g
      transform="translate({s.x} {s.y}) rotate({s.a}) scale(.83 .68)"
      >{@render chicken(id, i, 1, brown)}</g
    >{/each}
{/snippet}
{#snippet ricePot(id: string, closed: number)}
  {@render pot("#aa8a52")}{@render rice(1)}{@render flock(id, 1)}{@render cover(
    closed,
    -1,
  )}
{/snippet}
{#snippet minutes(x: number, y: number, text: string, t: number, k = 1)}
  <g transform="translate({x} {y}) scale({k}) translate(-46 -42)">
    <rect
      x="9"
      y="67"
      width="74"
      height="17"
      rx="8"
      fill="#4c594a"
      stroke="none"
    />{@render timer(text, t)}
  </g>
{/snippet}
