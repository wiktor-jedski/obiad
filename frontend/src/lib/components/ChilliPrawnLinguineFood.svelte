<svelte:options namespace="svg" />

<script module lang="ts">
  import { mix, part, bowl } from "./ZucchiniKitchen.svelte";
  import { sites } from "./MejadraKitchen.svelte";
  import { spaghetti } from "./CarbonaraFood.svelte";
  import { prawn } from "./KungPoPrawnsFood.svelte";
  import { tomatoHalf } from "./WarmRoastAsparagusSaladFood.svelte";
  import { leaf } from "./MediterraneanPastaSaladFood.svelte";
  import { lettuce } from "./FalafelPitaFood.svelte";
  import { rocket } from "./PotatoSaladFood.svelte";
  export {
    pea,
    trimmedPea,
    dressingBowl,
    zest,
    zestSites,
    pasta,
    topping,
    herbs,
    mixedPasta,
    greens,
    basil,
    chip,
  };
  export const ids = [-1, 1];
  const zestSites = sites(32);
  export const vegSites = [
    [-46, -4, -10],
    [-24, 4, 8],
    [4, -9, 12],
    [32, -1, -18],
    [44, 8, -14],
    [-9, 9, 13],
  ];
  export const prawns = [
    [-48, -5, -25],
    [-3, -7, 8],
    [47, -6, -10],
    [-29, 7, 10],
    [22, 9, -14],
  ];
  export const tomatoes = [
    [-62, 3, -14],
    [-27, -9, 10],
    [19, -7, 23],
    [59, 3, -10],
    [-5, 8, 7],
    [37, 10, -16],
  ];
  export const aromatics = sites(30);
  export const basilSites = sites(12);
  const salad = sites(17).sort((a, b) => a.y - b.y);
  const ribbons =
    "M-51 -1 C-47 -8 -33 -11 -19 -9 S7 -11 17 -8 S41 -8 48 -4 M-46 4 C-49 10 -32 13 -15 10 S5 7 15 10 S39 11 47 5 M-32 -6 C-43 -11 -22 -14 -7 -12 S19 -5 31 -8";
  const drizzle = "M-47 -1 q9.4 6.4 18.8 0 t18.8 0 t18.8 0 t18.8 0 t18.8 0";
  // The cut pod has the same outline on the board, in the pot and on the plate.
  const pod =
    "M-53 -3 Q-47 -4 -43 -7 Q-36 -14 -26 -12 Q-17 -12 -9 -9 Q7 -11 18 -6 Q34 -5 47 -10 L54 -14 Q48 -4 36 2 Q12 14 -14 12 Q-36 11 -44 3 L-50 2Z";
</script>

{#snippet pea()}
  <path d={pod} fill="#67a348" stroke="#3f6b39" stroke-width="1.7" />
  <path
    d="M-48 -2 Q-51 -6 -55 -8 L-53 -12 Q-45 -10 -42 -6 L-41 -3Z"
    fill="#76974c"
    stroke="#496736"
    stroke-width="1.4"
  />
  <path
    d="M-41 -4 Q-14 -1 4 -1 T43 -6 M-35 3 Q-15 12 11 6"
    fill="none"
    stroke="#a8d078"
    stroke-width="1.7"
  />
  {#each [-33, -17, 0, 17] as x, i (x)}<path
      d="M{x} {1 - i * 0.55} q3 -6 9 -3"
      fill="none"
      stroke="#c2da8a"
      stroke-width="1.8"
    />{/each}
{/snippet}
{#snippet trimmedPea()}
  <svg
    x="-40"
    y="-15"
    width="83"
    height="30"
    viewBox="-40 -15 83 30"
    overflow="hidden">{@render pea()}</svg
  >
  <path d="M-40 -8v13 M43 -8.5v6.1" stroke="#b6cd73" stroke-width="1.9" />
{/snippet}
{#snippet zest(i: number)}<path
    d={i % 2
      ? "M-3 .8q2.2 -3.4 4 -1.6t2 -1.5"
      : "M-3.5 -.8q2 2.7 4.1 .2l2 -1.3"}
    fill="none"
    stroke={i % 3 ? "#7a9e3f" : "#9eb24a"}
    stroke-width="1.7"
  />{/snippet}
{#snippet dressingBowl(
  juice: number,
  cream: number,
  seasoning = 0,
  remaining = 1,
)}
  <g transform="scale(.80 .76)"
    >{@render bowl()}
    {#if juice > 0 && remaining > 0}<ellipse
        rx={63 * Math.sqrt(juice * remaining)}
        ry={13 * Math.sqrt(juice * remaining)}
        fill={"rgb(" +
          mix(206, 246, cream) +
          " " +
          mix(217, 239, cream) +
          " " +
          mix(139, 201, cream) +
          ")"}
        stroke="#b8ba83"
        stroke-width="1.2"
      />{/if}
    {#if remaining > 0}{#each zestSites as s (s.i)}<g
          transform="translate({s.x *
            (17 + 39 * juice) *
            Math.sqrt(remaining)} {s.y *
            (4 + 6 * juice) *
            Math.sqrt(remaining)}) rotate({s.angle}) scale({1 - 0.24 * cream})"
          opacity={1 - 0.58 * cream}>{@render zest(s.i)}</g
        >{/each}
      {#each zestSites as s (s.i)}{#if s.i % 3 === 0}<circle
            cx={s.y * 48 * Math.sqrt(remaining)}
            cy={s.x * 9 * Math.sqrt(remaining)}
            r="1.1"
            fill="#665849"
            stroke="none"
            opacity={seasoning}
          />{/if}{/each}
    {/if}
  </g>
{/snippet}
{#snippet chip(i: number)}
  <path
    d={i % 2
      ? "M-2.8 -.8 l2.5 -1.6 3.2 1.1 -.7 2.5 -3.2 .2Z"
      : "M-3 -1.3 l1 -1.4 4.7 1 -.4 2.4 -3.2 .7Z"}
    fill={i % 2 ? "#f2dfae" : "#df5740"}
    stroke={i % 2 ? "#b2986d" : "#ad4337"}
    stroke-width=".8"
  />
{/snippet}
{#snippet pasta(withPeas: boolean, piled = 0)}
  <g
    transform="translate(0 {-6 * piled}) scale({1 + 0.4 * piled} {1 +
      0.76 * piled})"
  >
    {@render spaghetti()}
    {#if withPeas}<g fill="none" stroke-linecap="round">
        <path d={ribbons} stroke="#a27c43" stroke-width="3.9" />
        <path d={ribbons} stroke="#f6dfa0" stroke-width="2.5" />
      </g>{/if}
  </g>
  {#if withPeas}{#each vegSites as v (v)}<g
        transform="translate({v[0]} {v[1]}) rotate({v[2]}) scale(.33 .31)"
        >{@render trimmedPea()}</g
      >{/each}{/if}
{/snippet}
{#snippet topping(kind: "prawn" | "tomato", cook: number)}
  {#if kind === "prawn"}<g transform="scale(.54 .50)"
      >{@render prawn(0, cook)}</g
    >
  {:else}<g transform="scale(.65 .65)">{@render tomatoHalf(cook * 0.51, 0.6)}</g
    >{/if}
{/snippet}
{#snippet basil(id: string, i: number)}
  <g clip-path="url(#{id}-leaf{i % 2})">{@render leaf()}</g>
{/snippet}
{#snippet herbs(id: string)}
  {#each basilSites as s (s.i)}<g
      transform="translate({s.x * 65} {s.y * 12}) rotate({s.angle +
        s.i * 17}) scale(.45)">{@render basil(id, s.i)}</g
    >{/each}
{/snippet}
{#snippet mixedPasta(id: string, withBasil: boolean)}
  {@render pasta(true, 1)}
  {#each aromatics as s (s.i)}<g
      transform="translate({s.x * 67} {s.y * 14}) rotate({s.angle})"
      >{@render chip(s.i)}</g
    >{/each}
  {#each prawns as v (v)}<g transform="translate({v[0]} {v[1]}) rotate({v[2]})"
      >{@render topping("prawn", 1)}</g
    >{/each}
  {#each tomatoes as v (v)}<g
      transform="translate({v[0]} {v[1]}) rotate({v[2]})"
      >{@render topping("tomato", 1)}</g
    >{/each}
  {#if withBasil}{@render herbs(id)}{/if}
{/snippet}
{#snippet greens(dressed: number)}
  {#each salad as s (s.i)}
    {@const coat = part(
      dressed,
      0.07 + (s.x + 1) * 0.375,
      0.15 + (s.x + 1) * 0.375,
    )}
    <g
      transform="translate({s.x * 47} {s.y * 12 - 3}) rotate({s.angle +
        (s.i % 3) * 21})"
    >
      {#if s.i % 3 === 0}<g transform="scale(.52 .48)">{@render lettuce()}</g
        >{:else}<g transform="scale(.96)">{@render rocket()}</g>{/if}
      {#if coat > 0}<path
          d="M-8 -5q2.8 -1.3 5.2 .9"
          stroke="#f3e7b9"
          stroke-width="2.8"
          fill="none"
          pathLength="1"
          stroke-dasharray="{coat} 2"
        />{/if}
    </g>
  {/each}
  {#if dressed > 0.07}
    {@const amount = part(dressed, 0.07, 0.82)}
    <g fill="none">
      <path
        d={drizzle}
        stroke="#a69865"
        stroke-width="4"
        pathLength="1"
        stroke-dasharray="{amount} 2"
      />
      <path
        d={drizzle}
        stroke="#f8efc9"
        stroke-width="2.8"
        pathLength="1"
        stroke-dasharray="{amount} 2"
      />
    </g>
  {/if}
{/snippet}
