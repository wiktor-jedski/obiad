<svelte:options namespace="svg" />

<script module lang="ts">
  import { sites } from "./MejadraKitchen.svelte";
  import { longGrain, shreds } from "./CurryRiceWithChickenFood.svelte";
  import { mince } from "./CabbageRollFood.svelte";
  import { zest } from "./ChilliPrawnLinguineFood.svelte";
  import PadThaiBite from "./PadThaiBite.svelte";
  import { ease, mix, part } from "./ZucchiniKitchen.svelte";
  export { cucumber, moon, rice, serving, squeeze };
  export const grains = sites(62),
    curls = sites(32),
    crumbles = sites(22),
    flecks = sites(15);
  export const moons = [
    [-22, -4, -27],
    [-7, -8, -14],
    [8, -6, 9],
    [22, -3, 19],
    [-14, 1, -17],
    [1, -1, 7],
    [15, 1, 25],
    [-3, 5, -11],
  ];
</script>

{#snippet cucumber()}
  <path
    d="M-48 0Q-48 -10 -40 -11Q-14 -14 14 -12L40 -11Q50 -8 48 2Q46 12 36 12Q12 11 -10 13Q-36 15 -43 10Q-48 7 -48 0Z"
    fill="#51814b"
    stroke="#395f3e"
    stroke-width="1.7"
  />
  <path
    d="M-40 -5Q-16 -10 8 -8T40 -6 M-29 8Q-15 9 -3 7"
    fill="none"
    stroke="#89a962"
    stroke-width="2.3"
  />
  <path
    d="m-36 2 2 -1m10 -1 2 -1m11 5 2 -1m9 -7 2 -1m10 5 2 -1m13 -2 1 -1"
    stroke="#b6c27b"
    stroke-width="1.6"
  />
{/snippet}
{#snippet moon(pickle = 0)}
  <path
    d="M-12 -4.7L12 -4.7Q12 2.8 6.4 6.1Q1 9 -5.3 6.9Q-11.5 4.7 -12 -3Z"
    fill={pickle ? "#83a05b" : "#59874f"}
    stroke="#4e7443"
    stroke-width="1.2"
  />
  <path
    d="M-11.7 -5.5L11.6 -5.5Q11 2.4 5 4.8Q-3 8 -9 1.7Z"
    fill={pickle ? "#dae2a1" : "#dfedbd"}
    stroke="#a9bf81"
    stroke-width=".8"
  />
  <path
    d="m-6 -3 1.4 2 M-1 -3.2 .4 2.7 M4 -3.3 -1.2 2.2"
    fill="none"
    stroke="#b5bf7c"
    stroke-width="1.7"
  />
  {#if pickle}<path
      d="M-7 -3.7h5"
      fill="none"
      stroke="#f7f5d1"
      stroke-width="1.4"
    />{/if}
{/snippet}
{#snippet rice(amount: number, fluff = 1, zested = 1)}
  {#if amount > 0}<g transform="scale({Math.sqrt(amount)} {Math.sqrt(amount)})">
      <path
        d="M-57 2Q-53 -9 -43 -8Q-38 -15 -25 -13Q-15 -21 -4 -18Q8 -22 20 -15Q33 -17 40 -10Q54 -10 58 2Q46 11 14 12Q-28 15 -57 2Z"
        fill="#f2ead4"
        stroke="#bbac92"
        stroke-width="1.3"
      />
      {#each grains as s (s.i)}<g
          transform="translate({s.x * (47 + 5 * fluff)} {s.y * (9 + 3 * fluff) -
            4 -
            3 * fluff * (1 - Math.abs(s.x))}) rotate({s.angle +
            (s.i % 3) * 29 +
            12 * fluff}) scale(.67)">{@render longGrain(s.i, 1, 0.04)}</g
        >{/each}
      {#if zested > 0}<g opacity={zested}
          >{#each flecks as s (s.i)}<g
              transform="translate({s.x * 46} {s.y * 10 -
                6}) rotate({s.angle}) scale(.68)">{@render zest(s.i)}</g
            >{/each}</g
        >{/if}
    </g>{/if}
{/snippet}
{#snippet serving(kind: number)}
  {#if kind === 0}{@render rice(1)}
  {:else if kind === 1}{#each crumbles as s (s.i)}<g
        transform="translate({s.x * 26} {s.y * 8 -
          4 * (1 - Math.abs(s.x))}) rotate({s.angle}) scale(.75)"
        >{@render mince(1)}</g
      >{/each}
  {:else if kind === 2}{#each curls as s (s.i)}<g
        transform="translate({s.x * 24} {s.y * 7 -
          4 * (1 - Math.abs(s.x))}) rotate({s.angle}) scale(.74)"
        >{@render shreds(s.i)}</g
      >{/each}
  {:else}{#each moons as m (m)}<g
        transform="translate({m[0] * 0.78} {m[1] *
          0.83}) rotate({m[2]}) scale(.68 .7)">{@render moon(1)}</g
      >{/each}{/if}
{/snippet}
{#snippet squeeze(t: number, x: number, y: number, targetY: number, size = 1)}
  {@const lift = ease(t, 0, 0.2) - ease(t, 0.78, 1)}
  {@const press = ease(t, 0.21, 0.42) - 0.65 * ease(t, 0.65, 0.82)}
  {#if t < 1}<g
      transform="translate({x + 29 * (1 - lift)} {y -
        16 * (1 - lift)}) rotate({18 + 19 * lift}) scale({size *
        (1 - 0.38 * press)} {size * (1 + 0.11 * press)})"
      opacity={1 - ease(t, 0.83, 1)}><PadThaiBite kind="lime" /></g
    >{/if}
  {#each flecks as s (s.i)}
    {@const f = part(t, 0.29 + s.i * 0.018, 0.47 + s.i * 0.018)}
    {#if f > 0 && f < 1}<path
        d="M0 -3q3.3 4.2 .6 5q-3 .3 -2 -2Z"
        transform="translate({x + mix(s.x * 2, s.x * 17, f)} {mix(
          y + 7,
          targetY + 4 * s.y,
          f * f,
        )})"
        fill="#d5e5a5"
        stroke="#91ae69"
        stroke-width=".8"
      />{/if}
  {/each}
{/snippet}
