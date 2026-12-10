<svelte:options namespace="svg" />

<script module lang="ts">
  import { strip } from "./BeefStroganoffFood.svelte";
  import { coin } from "./BeefStewFood.svelte";
  import { onionMoon } from "./GyrosWithPastaAndVegetablesFood.svelte";
  import { mushroomSection } from "./ButtonMushroomSlices.svelte";
  import { chunk } from "./RatatouilleFood.svelte";
  import { spoon, bowl, ease, part, mix } from "./ZucchiniKitchen.svelte";
  import { stream } from "./OssobucoFood.svelte";

  export { beef, veg, mince, marinating, measure };
  export type Vegetable = "onion" | "carrot" | "pepper" | "celery" | "mushroom";
  export type Spot = { i: number; x: number; y: number; a: number };
  export const beefSites: Spot[] = [
    [-53, -6, -16],
    [-28, -12, -12],
    [-8, -5, 18],
    [-50, 6, 9],
    [2, -15, -7],
    [27, -13, 15],
    [50, -8, 26],
    [28, -2, -18],
    [-24, 5, -12],
    [4, 9, 21],
    [33, 11, -4],
    [58, 4, -21],
  ].map(([x, y, a], i) => ({ x, y, a, i }));
  const kinds: Vegetable[] = [
    "carrot",
    "celery",
    "mushroom",
    "pepper",
    "onion",
  ];
  function scatter(n: number, x: number, y: number) {
    return Array.from({ length: n }, (_, i) => {
      const a = i * 2.39996,
        r = Math.sqrt((i + 0.5) / n);
      return {
        i,
        x: x * r * Math.cos(a),
        y: y * r * Math.sin(a),
        a: ((i * 31) % 72) - 36,
      };
    }).sort((a, b) => a.y - b.y);
  }
  export const vegSites = scatter(22, 76, 15.8).map((s) => ({
    ...s,
    kind: kinds[s.i % 5],
  }));
  export const minceSites = scatter(31, 59, 12);
  export const plateX = 247,
    plateY = 48,
    plateScale = 0.74;
  export const plateSpot = (s: Spot) => ({ x: s.x * 0.78, y: s.y * 0.72 - 2 });
  export const bowlSpot = (s: Spot) => ({ x: s.x * 0.78, y: s.y * 0.69 - 2 });
  export const landed = (t: number) => ease(t, 0.33, 0.79);
  const grains = [-9, -6, -3, 0, 3, 6, 9];
</script>

{#snippet beef(brown: number, coat: number, glaze = 0)}
  {@render strip(brown)}
  {#if coat > 0}<path
      d="M-14 -.9 Q-13 -4 -7 -3 Q-2 -4 3 -2 L13 -3 Q17 -3 13 1 Q8 3 2 2 L-9 4 Q-14 3 -14 -.9Z"
      fill="#edcbb3"
      opacity={0.38 * coat}
      stroke="none"
    />{/if}
  {#if glaze > 0}<path
      d="M-14 -1 Q-12 -4 -8 -3 Q-1 -5 3 -2 L13 -3 Q17 -3 14 1 Q9 4 1 3 L-8 4 Q-14 4 -14 -1Z"
      fill="#7e391d"
      opacity={glaze * 0.53}
      stroke="none"
    />{/if}
  <path
    d="M-11 -.5 q4 -2 8 -1.5 m6 1 6 -1.1"
    stroke={glaze ? "#f6c587" : "#f9e3ca"}
    stroke-width={1 + glaze * 0.55}
    fill="none"
    opacity={0.12 + 0.66 * coat + 0.7 * glaze}
  />
{/snippet}

{#snippet veg(kind: Vegetable)}
  {#if kind === "carrot"}<g transform="scale(.73 .60)">{@render coin()}</g>
  {:else if kind === "pepper"}<g transform="scale(.93 .85)"
      >{@render chunk("pepper", 0)}</g
    >
  {:else if kind === "onion"}<g transform="translate(0 3) scale(.61 .48)"
      >{@render onionMoon()}</g
    >
  {:else if kind === "mushroom"}<g
      transform="translate(0 5) rotate(-14) scale(.35 .37)"
      >{@render mushroomSection()}</g
    >
  {:else}<path
      d="M-8 -4 Q-4 .4 0 -2 Q4 -2 7 -6 L9 -1 Q5 5 -1 5 Q-7 6 -9 .5Z"
      fill="#9dbb72"
      stroke="#5d804a"
      stroke-width="1.15"
    /><path
      d="M-7 -2 Q.5 4 7 -4"
      stroke="#d5e49b"
      stroke-width="2.3"
      fill="none"
    />{/if}
{/snippet}

{#snippet mince(i: number, golden: number)}
  <path
    d={i % 3
      ? "M-2.7 -.6 l1.1 -2 3.4 .3 1.1 2.4 -2.6 1.8 -2.8 -.8Z"
      : "M-2.5 1 l.3 -2.4 3.5 -1.4 1.6 2.3 -1.2 2Z"}
    fill={i % 3
      ? `rgb(${245 - 12 * golden} ${231 - 22 * golden} ${191 - 33 * golden})`
      : "#dab679"}
    stroke={i % 3 ? "#ac976e" : "#ac864f"}
    stroke-width=".65"
  />
{/snippet}

{#snippet marinating(coat: number, turn = 0)}
  {@render bowl()}
  {#if coat > 0}<ellipse
      rx="56"
      ry="10"
      cy=".3"
      fill="#cd9c83"
      stroke="#aa8c75"
      stroke-width="1"
      opacity={coat * 0.82}
    />{/if}
  {#each beefSites as s (s.i)}
    {@const at = bowlSpot(s)}
    <g
      transform="translate({at.x + 6 * Math.sin(turn) * Math.cos(s.i)} {at.y +
        2.7 * Math.sin(turn) * Math.sin(s.i)}) rotate({s.a +
        16 * Math.sin(turn)}) scale(.83)">{@render beef(0, coat)}</g
    >
  {/each}
{/snippet}

<!-- The measuring spoon pivots about its low edge (x,y). Grains or liquid leave that same edge. -->
{#snippet measure(
  t: number,
  x: number,
  y: number,
  tx: number,
  ty: number,
  color: string,
  size: number,
  dry = false,
)}
  {@const tilt = ease(t, 0.06, 0.27) - ease(t, 0.77, 0.94)}
  {@const used = ease(t, 0.25, 0.71)}
  {@const back = ease(t, 0.81, 1)}
  {#if t < 1}
    <g
      opacity={1 - back}
      transform="translate({x + 18 * back} {y - 16 * back}) rotate({-57 *
        tilt}) scale({size}) translate(12 -3)"
    >
      {@render spoon()}
      {#if used < 1}
        <g
          transform="translate({-8 * used} {2 * used}) scale({Math.sqrt(
            1 - used,
          )})"
        >
          {#if dry}<path
              d="M-12 1 q0 -4 4 -5 q2 -4 6 -3 q4 -3 8 .1 q6 .3 7 3 q-10 6 -25 5Z"
              fill={color}
              stroke="#b6a48b"
              stroke-width="1.1"
            />
          {:else}<ellipse
              rx="12.4"
              ry="5.9"
              transform="rotate(-20)"
              fill={color}
              stroke="none"
            /><path
              d="M-8 1 q3 -4 7 -4"
              fill="none"
              stroke="#fff0c1"
              stroke-width="1.2"
            />{/if}
        </g>
      {/if}
    </g>
    {#if dry}
      {#each grains as dx, i (dx)}
        {@const f = part(t, 0.25 + 0.048 * i, 0.49 + 0.048 * i)}
        {#if f > 0 && f < 1}<g
            transform="translate({mix(x, tx + dx, f)} {mix(
              y,
              ty,
              f * f,
            )}) rotate({i * 53})"
            fill={color}
            stroke="#b4a488"
            stroke-width=".5"
            ><path d="m-1.6 -1 2.2 -.8 1.8 2 -1.9 1.2 -1.6 -.8Z" /><circle
              cx="3.4"
              cy="-2.9"
              r=".95"
            /></g
          >{/if}
      {/each}
    {:else}{@render stream(
        x,
        y,
        tx,
        ty,
        color,
        3.8 * size,
        ease(t, 0.25, 0.34) - ease(t, 0.67, 0.77),
      )}{/if}
  {/if}
{/snippet}
