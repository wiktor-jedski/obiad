<svelte:options namespace="svg" />

<script module lang="ts">
  import { chunk } from "./RatatouilleFood.svelte";
  import { onionDie, mix } from "./ZucchiniKitchen.svelte";
  import { garlicMash } from "./PaprikaCreamPorkStewFood.svelte";
  import { sites } from "./MejadraKitchen.svelte";

  export { morsel, sofrito, thigh, seasonedStock, spice };
  export const onionColumns = [119, 132, 146, 159, 173, 184];
  export const kinds = ["tomato", "pepper"] as const;
  export const produceX = [165, 239];
  export const onionEndX = (c: number, b: number) => 101 + c * 16 + (b % 2) * 8;
  export const onionEndY = (b: number) =>
    101 + Math.floor(b / 2) * 17 + (b % 2) * 9;
  const onion = Array.from({ length: 36 }, (_, i) => ({
    kind: "onion" as const,
    x: 85 + 0.76 * (onionEndX(Math.floor(i / 6), i % 6) - 148),
    y: 120 + 0.76 * (onionEndY(i % 6) - 115),
    k: 0.62,
  }));
  const chopped = kinds.flatMap((kind, n) =>
    Array.from({ length: 12 }, (_, i) => ({
      kind,
      x: produceX[n] + 0.77 * [-40, -12.5, 12.5, 40][i % 4],
      y: 121 + 0.77 * [-28, 0, 28][Math.floor(i / 4)],
      k: 0.77,
    })),
  );
  const positions = sites(64);
  export const vegetables = [
    ...onion,
    ...chopped,
    ...Array.from({ length: 4 }, () => ({
      kind: "garlic" as const,
      x: 0,
      y: 0,
      k: 0.5,
    })),
  ].map((v, i) => ({ ...v, i, site: positions[(i * 27) % 64] }));
  const sauceFlecks = vegetables.filter((v) => v.i % 3 === 0);
  type Vegetable = (typeof vegetables)[number]["kind"];
  export const joints = [
    { x: 129, y: 89, a: -8 },
    { x: 184, y: 89, a: 8 },
    { x: 136, y: 102, a: 5 },
    { x: 188, y: 101, a: -9 },
  ];
  export const sauce = "#aa4c2b";
  export const spices = [
    "achiote",
    "cumin",
    "oregano",
    "salt",
    "pepper",
  ] as const;
  export const spiceSites = sites(10);
</script>

{#snippet morsel(kind: Vegetable)}
  {#if kind === "onion"}{@render onionDie()}
  {:else if kind === "garlic"}<g transform="scale(.7)">{@render garlicMash()}</g
    >
  {:else}{@render chunk(kind, 1)}{/if}
{/snippet}

{#snippet sofrito(turn: number, soft: number)}
  <ellipse
    cx="160"
    cy="96"
    rx={57 + 15 * soft}
    ry={10 + 7 * soft}
    fill="#c56536"
    opacity={soft}
    stroke="none"
  />
  {#each vegetables as v (v.i)}
    {@const theta = turn * 2 * Math.PI}
    {@const u = v.site.x * Math.cos(theta) - v.site.y * Math.sin(theta)}
    {@const w = v.site.y * Math.cos(theta) + v.site.x * Math.sin(theta)}
    <g
      transform="translate({160 + 64 * u} {96 + 12 * w}) rotate({v.site.angle +
        turn * 92}) scale({v.kind === 'garlic' ? 0.46 : 0.64} {0.65 -
        0.23 * soft})">{@render morsel(v.kind)}</g
    >
  {/each}
  <ellipse
    cx="160"
    cy="96"
    rx="72"
    ry="17"
    fill="#b15529"
    opacity={0.27 * soft}
    stroke="none"
  />
{/snippet}

{#snippet spice(which: (typeof spices)[number], i: number)}
  {#if which === "achiote"}<path
      d="M-6 2 q-2 -3 2 -4 q0 -3 4 -2 q3 -.5 4 2 q4 2 2 4 q-4 3 -12 0Z"
      fill="#ad3522"
      stroke="#7c3324"
      stroke-width=".8"
    /><path
      d="M-3 -1 q1 -2 4 -1"
      stroke="#e46c40"
      stroke-width="1"
      fill="none"
    />
  {:else if which === "cumin"}<path
      d="M-2 0 Q0 -2 2 -.8 Q2 .9 -1 1Z"
      fill="#ab7737"
      stroke="#785324"
      stroke-width=".5"
    />
  {:else if which === "oregano"}<path
      d="M-2 .9 q0 -3 4 -3 q-.2 3.9 -4 3Z"
      fill={i % 2 ? "#65723c" : "#86914b"}
      stroke="#586541"
      stroke-width=".55"
    />
  {:else if which === "salt"}<path
      d="m-1.6 -.2 1.4 -1.6 1.4 1.2 -1.3 1.6Z"
      fill="#fff7de"
      stroke="#b2ac93"
      stroke-width=".5"
    />
  {:else}<ellipse rx="1.3" ry="1" fill="#433b35" stroke="none" />{/if}
{/snippet}

<!-- The folded boneless thigh keeps its outline as it browns and braises. -->
{#snippet thigh(brown: number, braise = 0, underside = 0)}
  <path
    d="M-11 0 Q-10 -7 -1 -11 Q7 -14 14 -10 Q22 -9 24 -3 Q25 2 19 6 Q17 11 7 11 Q-1 14 -12 9 Q-20 8 -22 5 Q-23 0 -18 -2Z"
    fill={`hsl(${9 + brown * 19} ${46 + 10 * brown}% ${72 - 26 * brown - 4 * braise}%)`}
    stroke="#835649"
    stroke-width="1.65"
  />
  <path
    d="M-18 2 Q-19 -4 -12 -6 Q-9 -12 1 -11 Q9 -13 14 -8 Q20 -7 19 -3 Q18 1 11 4 Q3 9 -5 7 Q-11 7 -14 4Z"
    fill={`hsl(${27 + 6 * brown - 9 * braise} ${62 + 8 * brown}% ${87 - 28 * brown - 11 * braise}%)`}
    stroke={`hsl(21 38% ${63 - 20 * brown}%)`}
    stroke-width="1.05"
  />
  <path
    d="M-12 -3 q4 -4 9 -4 m2 2 q6 -5 11 -3 M-7 3 q5 .8 10 -2 M14 6 l3 -2"
    fill="none"
    stroke={brown > 0.5 ? "#e6a05d" : "#e2b9a2"}
    stroke-width="1.5"
  />
  <g opacity={brown} fill="#9c552b" stroke="none"
    ><path
      d="M-13 0 q3 -4 8 -3 l-2 2 -4 2Z M3 -8 q4 -2 8 -.5 l-2 1.5 -4 .2Z M4 3 l5 -2 -1 2 -4 1.2Z"
    /><circle cx="11" cy="-4" r=".95" /></g
  >
  <path
    d="M-12 8 q8 4 18 2 q7 0 12 -5"
    stroke="#94502c"
    fill="none"
    opacity={underside}
    stroke-width="2.3"
  />
  {#if braise > 0}<path
      d="M-12 -3 q5 -6 15 -5 M12 0 l3 -2"
      stroke="#f3bb79"
      stroke-width="1.8"
      fill="none"
      opacity={braise}
    />{/if}
{/snippet}

{#snippet seasonedStock(amount: number, braise: number)}
  {#if amount > 0}
    <g
      transform="translate({mix(132, 160, amount)} 95) scale({Math.sqrt(
        amount,
      )})"
    >
      <ellipse
        rx="75"
        ry="19"
        fill={`hsl(${26 - 9 * braise} 58% ${52 - 11 * braise}%)`}
        stroke="none"
      />
      {#each sauceFlecks as v (v.i)}
        <g
          transform="translate({67 * v.site.x} {14 * v.site.y}) rotate({v.site
            .angle}) scale(.46 .34)"
          opacity=".77">{@render morsel(v.kind)}</g
        >
      {/each}
      <path
        d="M-61 -3 q6 -3 14 -3 m48 17 10 -.6 m25 -16 8 1.5"
        stroke="#e6a65f"
        stroke-width="1.45"
        fill="none"
      />
    </g>
  {/if}
{/snippet}
