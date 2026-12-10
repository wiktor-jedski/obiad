<svelte:options namespace="svg" />

<script module lang="ts">
  import { half, garnish } from "./PotatoSaladFood.svelte";
  import { pod } from "./LiegeoiseSaladFood.svelte";
  import { egg } from "./MushroomCroquetteFood.svelte";
  import { piece } from "./ChickenBasquaiseFood.svelte";
  import { sites } from "./MejadraKitchen.svelte";
  export { potato, bean, coin, garlic, eggFace, quarter, herb, boiled, oil };
  export const potatoes = sites(12);
  export const beans = sites(8);
  export const cloves = sites(6);
  export const herbs = sites(26);
  // Pairs are close enough for a single scoop with the slotted spoon.
  export const pairs = [
    [-55, -4],
    [-28, 12],
    [0, -12],
    [28, 10],
    [55, -4],
  ];
  export const coins = pairs.flatMap(([x, y], pair) =>
    [-1, 1].map((s, j) => ({
      i: pair * 2 + j,
      pair,
      x: x + 8 * s,
      y: y + 4 * s,
      a: 12 * s + pair * 3,
    })),
  );
  export const inPot = [
    ...potatoes.map((v) => ({
      kind: "potato" as const,
      i: v.i,
      x: 47 * v.x,
      y: 8 * v.y - 1,
      a: v.angle * 1.1,
    })),
    ...beans.map((v) => ({
      kind: "bean" as const,
      i: v.i,
      x: 38 * v.x,
      y: 9 * v.y + 1,
      a: v.angle * 0.59,
    })),
    ...[
      [-37, 1, -29],
      [-12, -5, 18],
      [17, 3, -18],
      [39, -2, 25],
    ].map(([x, y, a], i) => ({ kind: "egg" as const, i, x, y, a })),
  ];
  export type Boiled = (typeof inPot)[number];
  const quarterPath = "M0 -21 Q7 -22 14 -6 Q18 6 11 15 Q7 21 0 21Z";
</script>

{#snippet potato(i: number, coat = 0)}
  <g
    transform="rotate({i % 2 ? 25 : -18}) scale({i % 2
      ? -0.76
      : 0.76} .71) translate(6 0)">{@render half(1, coat * 0.43)}</g
  >
{/snippet}
{#snippet bean(cooked: number)}
  <svg
    x="-38"
    y="-17"
    width="72"
    height="24"
    viewBox="-38 -17 72 24"
    overflow="hidden">{@render pod(cooked)}</svg
  >
{/snippet}
{#snippet coin(i: number, crisp = 0)}
  <g transform="scale({1 - 0.05 * crisp})"
    >{@render piece("chorizo", i)}
    {#if crisp > 0}<g opacity={crisp}>
        <ellipse
          cy="-1.6"
          rx="8.1"
          ry="6"
          fill="#9c3d27"
          fill-opacity=".37"
          stroke="#753720"
          stroke-width="1.2"
        />
        <path
          d="M-7 0 l1.8 1.7 m8 -6.9 1.7 .6 M2 3 l2 -.8"
          stroke="#713c29"
          stroke-width="1.45"
          fill="none"
        />
        <path
          d="m-4 -3.2 1.6 -.9 m4 4 1 -.7"
          stroke="#f1b269"
          stroke-width="1.5"
        />
      </g>{/if}
  </g>
{/snippet}
{#snippet garlic(i: number, soft = 0)}
  {@render piece("garlic", i)}
  {#if soft > 0}<path
      d="M-6 .1 q2 -4.4 7 -3.6 q5 .1 5.3 2.4 q-1.6 4.7 -8.7 4.2 q-3.1 -.4 -3.6 -3Z"
      fill="#d5a35b"
      stroke="none"
      opacity={soft * 0.49}
    />{/if}
{/snippet}
{#snippet herb(i: number)}<g transform="rotate({i * 31}) scale(.67)"
    >{@render garnish(1)}</g
  >{/snippet}
{#snippet eggFace()}
  {@render egg(false)}
  <path
    d="M0 -21 Q8 -21 14 -4 Q18 10 8 18 Q2 24 -7 18 Q-16 13 -14 2 Q-13 -10 -4 -19 Q-2 -21 0 -21Z"
    fill="#fffae8"
    stroke="#d5c9ad"
    stroke-width=".9"
  />
  <path
    d="M-.5 -10 C7 -11 12 -3 10 5 Q9 16 1 16 Q-7 17 -10 8 C-12 0 -8 -9 -.5 -10Z"
    fill="#f2a223"
    stroke="#d89324"
    stroke-width=".9"
  />
  <path
    d="M-7 4 Q-8 -2 -3 -5 Q2 -9 6 -4 Q9 1 6 7 Q2 14 -3 11 Q-6 10 -7 4Z"
    fill="#e88714"
    stroke="none"
  /><path
    d="M-5 0 q1 -3 4 -4"
    stroke="#ffd77b"
    stroke-width="1.8"
    fill="none"
  />
{/snippet}
{#snippet quarter(side: number, depth = 1)}
  <g transform="scale({side} 1)">
    <path d={quarterPath} fill="#fff8e4" stroke="#b9ad91" stroke-width="1.35" />
    <path
      d="M0 -9 C7 -10 12 -3 10 6 Q8.7 15 0 16Z"
      fill="#f4a32b"
      stroke="#d79224"
      stroke-width=".9"
    />
    <path d="M0 -6 Q6 -7 7 0 Q8 10 0 12Z" fill="#e88414" stroke="none" />
    <path
      d="M2 -4 q2.2 -.2 3.2 2.6"
      stroke="#ffcf6a"
      stroke-width="1.5"
      fill="none"
    />
    {#if depth > 0}<g transform="scale({depth} 1)"
        ><path
          d="M0 -21 Q-4 -13 -6 -3 Q-8 12 0 21Z"
          fill="#eee3be"
          stroke="#bcb295"
          stroke-width="1.1"
        /><path
          d="M0 -9 Q-5 -3 -4 5 Q-4 12 0 16Z"
          fill="#e99b26"
          stroke="none"
        /></g
      >{/if}
  </g>
{/snippet}
{#snippet boiled(v: Boiled, cooked = 1)}
  {#if v.kind === "potato"}<g transform="scale(.60)">{@render potato(v.i)}</g>
  {:else if v.kind === "bean"}<g transform="scale(.47 .66)"
      >{@render bean(cooked)}</g
    >
  {:else}<g transform="scale(.54)">{@render egg(true)}</g>{/if}
{/snippet}
{#snippet oil(amount: number, vinegar = 0)}
  {#if amount > 0}<g transform="translate(146 120) scale({Math.sqrt(amount)})">
      <path
        d="M-75 1 C-77 -6 -60 -10 -46 -11 Q-27 -20 -6 -16 Q14 -20 36 -15 C57 -14 82 -8 78 1 C77 12 57 13 40 14 Q18 21 -3 16 Q-29 18 -44 13 Q-69 11 -75 1Z"
        fill={vinegar > 0.5 ? "#b46c37" : "#c77539"}
        stroke="#9b5730"
        stroke-width="1.1"
      />
      <path
        d="M-65 -1 q9 -6 21 -6 M26 11 q20 0 31 -5 M8 -13 l9 .1"
        fill="none"
        stroke="#f0af5c"
        stroke-width="2"
      />
    </g>{/if}
{/snippet}
