<svelte:options namespace="svg" />

<script module lang="ts">
  import { sites } from "./MejadraKitchen.svelte";
  import { tin } from "./RadishPieFood.svelte";
  import { part } from "./ZucchiniKitchen.svelte";

  export {
    apple,
    wedge,
    core,
    crescent,
    sausage,
    dish,
    vegetable,
    vegetableBed,
  };
  export const links = [
    [-44, -15, -5],
    [44, -15, 6],
    [-69, 9, 7],
    [0, 14, -3],
    [69, 9, -7],
  ];
  export const veg = [
    ...sites(30).map((s) => ({ ...s, fruit: false })),
    ...sites(16).map((s) => ({ ...s, fruit: true, angle: -s.angle })),
  ];
  export const scoreX = [-16, 0, 16];
  export function scoreY(x: number) {
    return -9 + x * x * 0.004;
  }
  export const trim =
    "M-12 -5 Q-7 -4 -3 -12 Q0 -16 3 -12 Q6 -6 13 -4 Q2 -.3 -12 -5Z";
  const casing =
    "M-33 0 C-30 -9 -17 -16 -2 -16 Q18 -17 32 -6 C39 0 35 9 29 10 Q25 11 19 7 C8 0 -7 0 -19 6 Q-25 11 -30 10 Q-36 8 -33 0Z";
</script>

{#snippet apple(i: number)}
  <path
    d="M-1 -22 C-12 -29 -26 -23 -29 -10 C-34 5 -24 27 -12 30 Q-5 32 0 28 Q8 32 15 28 C27 21 34 -3 26 -18 Q18 -30 4 -23Z"
    fill={i ? "#c65737" : "#b83f39"}
    stroke="#743d2b"
    stroke-width="2"
  />
  <path
    d="M-24 -9 Q-21 -23 -12 -20 M-25 -2 l.5 4"
    fill="none"
    stroke="#f29c72"
    stroke-width="3.4"
  />
  <path
    d="M12 24 Q23 19 25 6 M16 -18 l1.6 1 M-17 16 l1 1"
    stroke="#e98b5b"
    fill="none"
    stroke-width="2"
  />
  <path
    d="M-7 -21 Q0 -16 7 -22"
    stroke="#853d29"
    fill="none"
    stroke-width="1.7"
  />
  <path
    d="M-.6 -20 Q-2 -29 4 -35 l3 2 Q1 -26 2 -20Z"
    fill="#735238"
    stroke="#563c2b"
    stroke-width="1.3"
  />
{/snippet}

<!-- The curved red edge is unpeeled. The pipped ridge meets the flat cut face. -->
{#snippet wedge(oil = 0, bake = 0)}
  <path
    d="M-20 -7 Q-2 -2 19 -6 Q16 6 6 12 Q-8 19 -17 5 Q-21 -1 -20 -7Z"
    fill={`hsl(${9 + 8 * bake} 58% ${44 - 9 * bake}%)`}
    stroke="#794330"
    stroke-width="1.5"
  />
  <path
    d="M-19 -7 Q0 -5 19 -6 C14 1 11 7 3 10 Q-12 15 -19 -7Z"
    fill={`hsl(${48 - 13 * bake} ${83 - 12 * bake}% ${87 - 23 * bake}%)`}
    stroke="#b68d5d"
    stroke-width="1.2"
  />
  <path
    d="M-15 -4 Q-11 5 -4 7"
    stroke="#fff0c1"
    fill="none"
    stroke-width="1.5"
  />
  <path
    d="M-12 -4 Q-5 -2 4 -3 M9 2 l3 -2"
    fill="none"
    stroke="#fff4b1"
    stroke-width="2.3"
    opacity={oil}
  />
{/snippet}
{#snippet core()}
  <path d={trim} fill="#ecddae" stroke="#be9f70" stroke-width="1.2" />
  <path d="M-2 -7 Q-5 -14 -1 -13 Q2 -10 -2 -7Z" fill="#76503a" stroke="none" />
{/snippet}
{#snippet crescent(soft = 0, bake = 0)}
  <g
    transform="scale(1 {1 - 0.3 * soft})"
    fill={`hsl(${47 - 15 * bake} 62% ${90 - 9 * soft - 20 * bake}%)`}
    fill-opacity={1 - 0.24 * soft}
    stroke={`hsl(${37 - 11 * bake} 41% ${56 - 15 * bake}%)`}
    stroke-width="1.1"
  >
    <path
      d="M-13 3 C-11 -7 -5 -12 2 -12 Q13 -11 14 2 Q9 -7 1 -7 Q-7 -7 -13 3Z"
    />
    <path d="M-8 3 Q-3 -7 3 -5 Q8 -5 10 2 Q0 -5 -8 3Z" />
  </g>
{/snippet}

{#snippet vegetable(
  fruit: boolean,
  i: number,
  soft: number,
  oil: number,
  bake = 0,
)}
  {#if fruit}<g transform="scale(.60 .57)">{@render wedge(oil, bake)}</g>
  {:else}<g transform="scale(.82)">{@render crescent(soft, bake)}</g>{/if}
{/snippet}
{#snippet dish()}
  <g transform="scale(1.17 1.16)">{@render tin()}</g>
{/snippet}
{#snippet vegetableBed(bake = 0)}
  <ellipse
    rx="104"
    ry="33"
    fill={`hsl(${47 - 17 * bake} 46% ${64 - 20 * bake}%)`}
    stroke="none"
  />
  {#each veg as v (`${v.fruit}:${v.i}`)}
    <g transform="translate({94 * v.x} {28 * v.y}) rotate({v.angle * 0.64})"
      >{@render vegetable(v.fruit, v.i, 1, 1, bake)}</g
    >
  {/each}
{/snippet}

{#snippet sausage(id: string, score = 0, glaze = 0, bake = 0)}
  <g stroke="#976f57" stroke-linejoin="round" stroke-width="1.6">
    <path
      d="M-30 4 l-7 -4 1 5 -3 3 8 .1 M32 1 l7 -3 -1 4 2 3 -8 1"
      fill={`hsl(${29 - 3 * bake} 45% ${78 - 32 * bake}%)`}
    />
    <path
      d={casing}
      fill={`hsl(${26 - 4 * bake} ${40 + 17 * bake}% ${84 - 35 * bake}%)`}
    />
    <path
      d="M-28 1 Q-18 -10 -6 -11 M4 -12 q9 -.2 16 4"
      stroke={`hsl(35 63% ${94 - 28 * bake}%)`}
      fill="none"
      stroke-width="3.1"
    />
    <path
      d="M-29 7 q4 1 8 -2 M14 2 q7 2 12 6"
      fill="none"
      stroke="#b38770"
      stroke-width="1.4"
    />
    <path
      d="M-23 -.4 l.8 -.8 m13 -9 l.9 -.4 m7 6.3 .8 -.5 m12 -6.3 .9 .3 m12 6.7 .6 .8 m-20 -5.3 .9 .2"
      fill="none"
      stroke="#997f69"
      stroke-width="1.75"
    />
    {#if glaze > 0}
      <clipPath id={id + "-glaze"}
        ><rect x="-36" y="-21" width={74 * glaze} height="38" /></clipPath
      >
      <g clip-path={"url(#" + id + "-glaze)"}>
        <path
          d={casing}
          stroke={`hsl(27 55% ${47 - 13 * bake}%)`}
          fill={`hsl(${36 - 13 * bake} ${62 - 4 * bake}% ${66 - 22 * bake}%)`}
        />
        <path
          d="M-30 1 Q-24 -7 -11 -10 M-5 -11 q8 -1 16 1 m7 2 7 4"
          stroke={`hsl(40 79% ${83 - 24 * bake}%)`}
          fill="none"
          stroke-width="2.4"
        />
        <path
          d="M-25 2 l2 -2 m13 -5 1 -.8 m9 -6 2 1 m9 5 1.5 -.2 m9 5 2 1"
          stroke="#6e6738"
          fill="none"
          stroke-width="1.55"
        />
        <path
          d="M-32 4 q1 -6 6 -9 M-10 -11 q5 -2 10 -1 M18 -6 q8 1 12 7"
          stroke="#8d4726"
          fill="none"
          stroke-width="3.4"
          opacity={bake}
        />
      </g>
    {/if}
    {#each scoreX as x, i (x)}
      {@const cut = part(score - i)}
      {#if cut > 0}
        <path
          d="M{x - 3} {scoreY(x) - 3} q3 1 6 8"
          pathLength="1"
          stroke-dasharray="{cut} 2"
          stroke={`hsl(${18 + 7 * bake} 41% ${51 - 27 * bake}%)`}
          stroke-width={2.8 + 1.1 * bake}
          fill="none"
        />
        <path
          d="M{x - 3.7} {scoreY(x) - 2.4} q3 1 6 8"
          pathLength="1"
          stroke-dasharray="{cut} 2"
          stroke={`hsl(33 66% ${89 - 12 * bake}%)`}
          stroke-width="1.15"
          fill="none"
        />
      {/if}
    {/each}
  </g>
{/snippet}
