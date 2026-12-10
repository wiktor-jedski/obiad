<svelte:options namespace="svg" />

<script module lang="ts">
  import { bay, paste } from "./OssobucoFood.svelte";
  import { cube } from "./BeefStewFood.svelte";
  import { sites } from "./MejadraKitchen.svelte";
  export { wedge, pod, onionBit, spice, pool, lamb, cookedPortion };
  export const onionBits = sites(115);
  export const meat = [
    [-49, -5],
    [-10, -11],
    [40, -8],
    [-62, 7],
    [-15, 8],
    [42, 8],
  ];
  export const wholeSpices = [
    ["cinnamon", -29, -5],
    ["bay", 32, -2],
    ["bay", -58, 4],
    ...sites(6).map((s) => ["cardamom", 64 * s.x, 14 * s.y]),
    ...sites(4).map((s) => ["clove", -58 * s.y, 14 * s.x]),
  ].map(([kind, x, y], i) => ({
    kind: String(kind),
    x: Number(x),
    y: Number(y),
    i,
  }));
  const oilDrops = sites(24);
</script>

<!-- One quarter, curved outer wall on the right, with the freshly exposed layers facing up. -->
{#snippet wedge()}
  <path
    d="M-10 12Q-10 -5 1 -16Q15 -11 17 4Q13 13 -4 15Z"
    fill="#ecdfae"
    stroke="#ac976c"
    stroke-width="1.3"
  />
  <path
    d="M-10 12Q-10 -7 1 -16Q9 -5 10 5Q5 11 -10 12Z"
    fill="#fff4d2"
    stroke="#c2b186"
    stroke-width="1.1"
  />
  <path
    d="M-7 9Q-6 -3 1 -11 M-3 9Q0 3 3 -6 M0 10Q5 7 6 1 M14 2Q12 -4 9 -7"
    fill="none"
    stroke="#cfba8e"
    stroke-width="1.25"
  />
{/snippet}
{#snippet pod(split: number)}
  <g stroke="#586541" stroke-width="1.3">
    <path
      d="M-16 0q1 -3 3 -3q5 -8 14 -6q9 0 14 8l2 1 -3 2q-6 7 -15 7q-8 -.6 -12 -6Z"
      fill="#a9b574"
    />
    <path
      d="M-11 -3Q0 -11 11 -2 M-10 4Q1 8 11 2"
      fill="none"
      stroke="#d5d995"
    />
    <path d="M-14 .8Q-3 -4 3 -2Q9 -.7 14 0" fill="none" stroke="#7c8952" />
    {#if split > 0}<g opacity={split} transform="scale(1 {split})"
        ><path
          d="M-11 0Q-5 -4 1 -3l3 -1 5 2 4 2Q4 6 -2 4l-3 -1Z"
          fill="#e2d99e"
          stroke="#7f8452"
        /><path
          d="M-8 .5q7 -5 17 -.5q-7 5 -17 .5Z"
          fill="#615333"
          stroke="none"
        />{#each [-4, 0, 4] as x (x)}<circle
            cx={x}
            cy={x === 0 ? -0.3 : 0.5}
            r="1.4"
            fill="#493a29"
            stroke="#8e7950"
            stroke-width=".6"
          />{/each}</g
      >{/if}
  </g>
{/snippet}
{#snippet onionBit(i: number, gold: number, red = 0)}
  <path
    d={i % 3 === 0
      ? "m-3 -.5 1.4 -1.7 3.8 -.1 1.1 2.4 -2.6 1.6 -3.2 -.3Z"
      : i % 3 === 1
        ? "m-3 -1.3 4.1 -.7 1.9 1.5 -1.1 2.1 -3.7 -.1Z"
        : "m-2.8 -.4 1.4 -1.6 3.5 .4 .7 2 -3.5 1.2Z"}
    fill={`hsl(${44 - 14 * gold - 13 * red} ${62 + 13 * gold}% ${85 - 31 * gold - 8 * red + (i % 4) * 1.6}%)`}
    stroke={`hsl(${40 - 14 * gold - 14 * red} 46% ${67 - 28 * gold - 4 * red}%)`}
    stroke-width=".75"
  />
{/snippet}
{#snippet spice(kind: string)}
  {#if kind === "cardamom"}<g transform="scale(.42)">{@render pod(1)}</g>
  {:else if kind === "clove"}<g
      transform="rotate(22)"
      stroke="#564235"
      stroke-width=".85"
      ><path d="m-1 -3 2 -.2 .1 8 -1.2 1.5Z" fill="#93694b" /><path
        d="M-2.8 -4l.7 -2.1 1.7 .6 1.3 -.5 1.3 2 -1.5 2.5 -2.5 .4Z"
        fill="#684737"
      /></g
    >
  {:else if kind === "cinnamon"}<g
      transform="rotate(-10)"
      stroke="#884a32"
      stroke-width="1.2"
      ><path
        d="M-18 -3l33 -1q5 .4 5 4q0 4 -5 4l-32 1q-4 -1 -4 -5Z"
        fill="#b77849"
      /><path
        d="m-14 -.8 24 -1 M-11 2l19 -.7"
        stroke="#dfa473"
        fill="none"
      /><ellipse cx="16" rx="3.5" ry="4" fill="#815035" /><path
        d="M16 -2q3 0 2 2q-1 2 -2 1"
        stroke="#dd9b62"
        fill="none"
      /></g
    >
  {:else if kind === "bay"}{@render bay()}
  {:else if kind === "tomato"}<g transform="scale(.65)">{@render paste()}</g>
  {:else if kind === "madras"}<path
      d="M-14 3q-3 -5 4 -8q0 -5 6 -4q5 -5 10 -1q7 -.5 7 5q6 4 1 7q-10 6 -28 1Z"
      fill="#a7522a"
      stroke="#784022"
      stroke-width="1.2"
    /><path
      d="m-8 -3 3 -2 3 .3m3 -3 4 1m-2 7 4 -.8"
      stroke="#e1a15c"
      stroke-width="1.3"
      fill="none"
    />
  {:else if kind === "paprika"}<path
      d="M-11 2q3 -3 5 -4q4 -6 8 -4q6 3 10 7q-7 4 -23 1Z"
      fill="#c4542a"
      stroke="#9d4728"
      stroke-width="1"
    /><path
      d="m-4 -.6 1 -.7m4 -1 1.7 1"
      fill="none"
      stroke="#ed9e54"
      stroke-width="1.3"
    />{/if}
{/snippet}
{#snippet pool(water: number, dairy: number, thick: number)}
  <g
    transform="translate(0 {2.8 * (1 - water) + 1.6 * thick}) scale({0.87 +
      0.13 * water -
      0.04 * thick} {0.82 + 0.18 * water - 0.11 * thick})"
  >
    <ellipse
      rx="92"
      ry="22"
      fill={`hsl(${16 + 2 * water + 5 * dairy - 6 * thick} ${65 + 3 * water - 8 * dairy + 5 * thick}% ${36 + 6 * water + 13 * dairy - 13 * thick}%)`}
      stroke="#ac5c36"
      stroke-width="1.1"
    />
    <g
      fill="none"
      stroke={thick > 0.5 ? "#cd7945" : "#e29c68"}
      stroke-width={1.3 + thick}
      ><path d="M-79 -1q5 -6 21 -9m67 28q25 1 44 -5m7 -22 13 3" /><path
        d="M-48 12q11 4 22 3m42 -30q13 0 20 2"
      /></g
    >
    {#each oilDrops as q (q.i)}<ellipse
        cx={85 * q.x}
        cy={18.2 * q.y}
        rx={1.5 + (q.i % 3)}
        ry={0.65 + (q.i % 2) * 0.5}
        fill="#de8b38"
        stroke="none"
        opacity={0.35 + 0.44 * thick}
      />{/each}
  </g>
{/snippet}
{#snippet lamb(i: number, cook: number, depth: number, coat: number)}
  <g transform="rotate({((i % 3) - 1) * 7}) scale(.97 .83)"
    >{@render cube(cook, depth)}
    <g opacity={coat}
      ><path
        d="M-13 -4l9 -5q4 -3 8 -.5l8 3.5q-4 3 -8 5q-3 1 -6 -1l-5 -1q-4 1 -6 -1Z"
        fill="#a7512b"
        stroke="none"
      /><path
        d="M-10 -4q3 -3 8 -3m4 3 5 -2"
        fill="none"
        stroke="#dc9154"
        stroke-width="1.5"
      /></g
    >
  </g>
{/snippet}
{#snippet cookedPortion(reduced = 1)}
  {@render pool(1, 1, reduced)}
  {#each wholeSpices as s (s.i)}<g
      transform="translate({s.x} {s.y}) rotate({(s.i % 3) * 13}) scale(.68)"
      opacity=".8">{@render spice(s.kind)}</g
    >{/each}
  {#each meat as m, i (m)}<g transform="translate({m[0]} {m[1] - 1})"
      >{@render lamb(i, 1, 0.65, 1)}</g
    >{/each}
{/snippet}
