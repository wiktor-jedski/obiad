<svelte:options namespace="svg" />

<script module lang="ts">
  import { chopped } from "./ChickenCouscousFood.svelte";
  import { bowl } from "./ZucchiniKitchen.svelte";
  export {
    pepperBack,
    pepperFlesh,
    pepperRibbon,
    butter,
    softButter,
    butterBowl,
    garlicMash,
    potatoCube,
    porkCube,
  };
  const back =
    "M-46 6 Q-48 -8 -40 -18 Q-33 -29 -20 -24 Q-10 -31 2 -24 Q16 -27 26 -18 Q42 -15 45 -4 Q51 8 40 14 Q22 22 3 19 Q-11 24 -22 18 Q-39 21 -46 6Z";
  const flecks = [
    [-14, -2],
    [-7, -6],
    [2, -3],
    [10, -5],
    [15, 0],
    [-4, 3],
    [7, 4],
  ];
</script>

{#snippet pepperFlesh()}
  <path d={back} fill="#de6444" stroke="#894538" />
  <path
    d="M-36 6 Q-37 -14 -23 -16 M-14 11 Q-17 -5 -8 -16 M4 12 Q6 -2 17 -10 M24 8 l9 -5"
    fill="none"
    stroke="#ef9672"
    stroke-width="2.6"
  />
{/snippet}
{#snippet pepperBack(roast: number)}
  <path
    d={back}
    fill={`hsl(${5 + 3 * roast} ${65 - 14 * roast}% ${52 - 14 * roast}%)`}
    stroke="#753b32"
  />
  <path
    d="M-38 4 Q-43 -17 -26 -18 M-19 10 Q-25 -5 -13 -18 M0 12 Q-3 -5 9 -15 M19 9 Q18 -1 30 -9"
    fill="none"
    stroke="#ef8966"
    stroke-width="3.4"
    opacity={1 - 0.58 * roast}
  />
  <g opacity={roast}>
    <path
      d="M-37 -12 q4 -10 14 -8 l5 4 -8 3 -3 5 -7 2Z M3 -17 q6 -5 11 -1 l-4 4 2 4 -7 4 -5 -3Z M26 -6 q9 -4 13 3 l-4 5 -7 -1Z"
      fill="#654039"
      stroke="#854b3c"
      stroke-width="1"
    />
    <path
      d="M-39 7 q4 -4 7 -2 l3 -4 m10 13 -4 -6 4 -8 -1 -4 m20 18 2 -5 -2 -5 5 -3 m11 10 3 -4 -1 -4"
      stroke="#7f493b"
      fill="none"
      stroke-width="1.7"
    />
  </g>
{/snippet}
{#snippet pepperRibbon(i: number)}
  <g transform="scale({i % 2 ? 1 : -1} 1)">
    <path
      d="M-20 1 Q-12 -7 -4 -5 Q6 -3 15 -8 L20 -7 Q14 1 4 2 Q-6 -1 -15 6 Q-19 8 -20 4Z"
      fill="#c94f35"
      stroke="#85432d"
      stroke-width="1.4"
    />
    <path
      d="M-15 2 q7 -5 14 -4 t14 -2"
      fill="none"
      stroke="#f18d60"
      stroke-width="1.6"
    />
  </g>
{/snippet}
{#snippet butter()}
  <path
    d="M-17 -4 l20 -5 15 4 -1 12 -23 4 -11 -5Z"
    fill="#f2cf70"
    stroke="#ac8c4c"
    stroke-width="1.5"
  />
  <path
    d="M-17 -4 l20 -5 15 4 -22 6Z"
    fill="#ffea9d"
    stroke="#c2a15b"
    stroke-width="1.1"
  />
  <path d="M-4 1 v8" stroke="#d5b662" stroke-width="1.3" />
{/snippet}
{#snippet softButter(herbs = 1)}
  <path
    d="M-23 3 Q-24 -2 -18 -5 Q-17 -11 -9 -9 Q-2 -16 7 -10 Q18 -12 18 -6 Q29 -1 21 5 Q15 10 5 8 Q-9 13 -20 8Z"
    fill="#f4d781"
    stroke="#ac8c4e"
    stroke-width="1.6"
  />
  <path
    d="M-16 -2 q8 -4 15 -2 m-13 9 q9 -4 17 -2"
    stroke="#ffebaa"
    stroke-width="2.5"
    fill="none"
  />
  <g opacity={herbs}
    >{#each flecks as f, i (f)}<g
        transform="translate({f[0]} {f[1]}) rotate({i * 38}) scale(.44)"
        >{@render chopped()}</g
      >{/each}</g
  >
{/snippet}
{#snippet butterBowl()}
  {@render bowl()}<g transform="translate(0 -3) scale(1.43 1.15)"
    >{@render softButter()}</g
  >
{/snippet}
{#snippet garlicMash()}
  <path
    d="M-12 2 q-3 -4 2 -5 q-1 -5 5 -4 q2 -5 6 -1 q6 -3 8 1 q6 -1 6 4 q6 5 -2 6 q-10 5 -23 -1Z"
    fill="#eeddad"
    stroke="#b89b70"
    stroke-width="1.3"
  />
  <path
    d="m-7 -1 3 -2 m3 3 4 -2 m2 4 4 -1"
    fill="none"
    stroke="#ffefc6"
    stroke-width="2"
  />
{/snippet}
{#snippet potatoCube(cooked = 0, paprika = 0)}
  <g stroke="#ae8d4e" stroke-width="1.4">
    <path
      d="M-12 -6 L0 -10 L12 -5 L11 7 L0 12 L-12 7Z"
      fill={cooked ? "#e5c071" : "#efd99e"}
    />
    <path
      d="M-12 -6 L0 -10 L12 -5 L0 1Z"
      fill={cooked ? "#f6df95" : "#fff1c1"}
    />
    <path d="M0 1 v11" fill="none" />
    <path d="M-8 -5 l4 -1" stroke="#fff1bb" />
    <path
      d="m-8 -5 2 -.6 m5 0 2 -1 m3 2 1 .5 m-11 6 1 -1 m10 2 1 -1"
      fill="none"
      stroke="#b75433"
      stroke-width="2.4"
      opacity={paprika}
    />
  </g>
{/snippet}
{#snippet porkCube(brown = 0, sauce = 0)}
  <g stroke="#845449" stroke-width="1.35">
    <path
      d="M-12 -5 Q-10 -8 -4 -9 L4 -10 12 -5 11 5 Q8 10 1 11 L-9 7Z"
      fill={`hsl(${7 + 15 * brown} ${54 - 10 * brown}% ${72 - 29 * brown}%)`}
    />
    <path
      d="M-12 -5 L-4 -9 4 -10 12 -5 4 0 Q1 2 -3 0Z"
      fill={`hsl(${8 + 17 * brown} ${66 - 16 * brown}% ${84 - 25 * brown}%)`}
    />
    <path
      d="M-7 -5 l5 -2 m3 10 -.5 3"
      fill="none"
      stroke={brown > 0.5 ? "#e3b182" : "#f8cec2"}
    />
    <path
      d="M-7 0 l3 2 m8 -6 3 -1 m-5 9 2 -1"
      fill="none"
      stroke="#7f492e"
      opacity={brown}
      stroke-width="2"
    />
    <path
      d="M-10 -3 q4 -3 7 0 t7 -1 q3 0 2 3 l-3 2 -3 -1 -1 -2 -4 2Z"
      fill="#e2af83"
      stroke="none"
      opacity={sauce}
    />
  </g>
{/snippet}
