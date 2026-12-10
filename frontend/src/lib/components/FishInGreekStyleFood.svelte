<svelte:options namespace="svg" />

<script module lang="ts">
  import { carrot } from "./BeefStewFood.svelte";
  import { bay } from "./OssobucoFood.svelte";
  import { tin } from "./RadishPieFood.svelte";

  export { cod, portion, root, leek, ring, strand, spice, topping, fishDish };
  export const pieces = [0, 1, 2, 3, 4, 5];
  export const cuts = [-76, -24, 24, 76];
  export const middles = [-50, 0, 50];
  export const dishX = [-48, 0, 48];
  export const rootL = [-45, -45, -28];
  export const rootR = [45, 45, 28];
  const codFace =
    "M-72 -2 Q-56 -4 -39 -12 Q-31 -16 -24 -16 Q1 -26 24 -19 Q41 -22 60 -15 Q77 -10 73 0 Q72 10 54 13 Q40 17 24 15 Q-2 17 -24 11 Q-43 9 -58 5 Q-72 5 -72 -2Z";
  const bulb =
    "M-27 -5 Q-28 -16 -16 -20 Q-10 -25 -3 -20 L1 -23 L7 -20 Q28 -19 27 -3 Q30 5 23 10 L21 17 L14 16 L9 23 L4 20 L-3 25 L-9 19 Q-18 20 -20 12 Q-28 9 -27 -5Z";
  const parsley =
    "M-44 4 Q-27 2 -12 -6 Q4 -16 26 -18 Q41 -19 44 -8 Q47 7 30 10 Q7 9 -9 8 Q-30 6 -44 4Z";
  const flakeMarks = [-48, -30, -10, 8, 29, 48];
  export const scatter = Array.from({ length: 48 }, (_, i) => {
    const r = Math.sqrt((i + 0.4) / 48),
      a = i * 2.4;
    return {
      i,
      x: Math.cos(a) * r,
      y: Math.sin(a) * r,
      angle: ((i * 43) % 126) - 63,
    };
  });
</script>

<!-- One silhouette from thawing to frying: the tapered tail, loin and thick end
     are cut out of this same fillet, not three identical rectangular fish sticks. -->
{#snippet cod(flour = 0, gold = 0)}
  <path
    d={codFace}
    fill="#b1ae9b"
    transform="translate(0 3)"
    stroke="#756f62"
    stroke-width="1.7"
  />
  <path d={codFace} fill="#e6dfcc" stroke="#8d887a" stroke-width="1.7" />
  <path
    d="M-61 0 Q-38 0 -21 -7 T22 -11 Q42 -9 60 -12"
    fill="none"
    stroke="#c5b3a5"
    stroke-width="2.3"
  />
  {#each flakeMarks as x, i (x)}
    <path
      d="M{x - 7} {i === 0 ? 0 : -7} q8 -1 14 -6 m-10 12 q7 -1 12 -5"
      fill="none"
      stroke="#f9f5e6"
      stroke-width="2"
    />
  {/each}
  {#if flour > 0}
    <path
      d={codFace}
      fill="#fcf3d9"
      stroke="#998869"
      stroke-width="1.8"
      opacity={flour * 0.7}
    />
    <path
      d="M-58 0 h2 m8 -5 h2 m7 5 h2 m8 -8 h2 m7 -4 h2 m2 13 h2 m10 -17 h2 m9 11 h2 m7 -8 h2 m10 13 h2 m8 -13 h2 m5 5 h2 m8 -8 h2"
      fill="none"
      stroke="#fffdf3"
      stroke-width="2.2"
      opacity={flour}
    />
  {/if}
  {#if gold > 0}
    <g opacity={gold}>
      <path d={codFace} fill="#dca34e" stroke="#966630" stroke-width="2" />
      <path
        d="M-67 0 q16 -1 28 -8 m17 -2 q13 -6 22 -6 m9 2 q13 3 23 -1 m8 9 q15 -9 25 -4 M-29 5 q13 1 21 -3 m23 7 q13 1 22 -4"
        stroke="#f8d78a"
        fill="none"
        stroke-width="3"
      />
      <path
        d="M-57 2 l6 -2 m15 -6 4 -1 m14 7 7 -2 m18 -12 7 -2 m6 17 9 -3 m9 -10 7 -1 m9 13 5 -2 m10 -8 3 -2"
        fill="none"
        stroke="#ad7034"
        stroke-width="2.5"
      />
    </g>
  {/if}
{/snippet}

{#snippet portion(i: number, flour = 0, gold = 0, seasoned = false)}
  {@const lo = cuts[i]}
  {@const hi = cuts[i + 1]}
  <svg
    x={lo - middles[i]}
    y="-26"
    width={hi - lo}
    height="50"
    viewBox="{lo} -26 {hi - lo} 50"
    overflow="hidden"
  >
    {@render cod(flour, gold)}
    {#if i > 0}<path
        d="M{lo + 0.7} {i === 1 ? -15 : -18} v{i === 1 ? 28 : 35}"
        stroke={gold > 0.5 ? "#a77132" : "#c1bba8"}
        stroke-width="1.5"
      />{/if}
    {#if i < 2}<path
        d="M{hi - 0.7} {i === 0 ? -15 : -18} v{i === 0 ? 28 : 35}"
        stroke={gold > 0.5 ? "#a77132" : "#b5ac99"}
        stroke-width="1.5"
      />{/if}
    {#if seasoned}<g opacity={1 - 0.75 * flour}>
        {#each [-13, -6, 2, 9, 16] as dx, j (dx)}<circle
            cx={middles[i] + dx}
            cy={j % 2 ? 0.5 : -2.7}
            r="1.2"
            fill={j % 2 ? "#fef9eb" : "#4d453a"}
            stroke="none"
          />{/each}
      </g>{/if}
  </svg>
{/snippet}

{#snippet root(kind: number, skin: boolean)}
  {#if kind === 0}
    <g transform="translate(-45 0) scale(.645 .92)">{@render carrot()}</g>
    {#if skin}<path
        d="M-42 1 Q-14 -7 28 -12 Q44 -14 45 0 Q43 13 32 12 Q-8 9 -42 1Z"
        fill="#c07a42"
        stroke="#976038"
        stroke-width="1.6"
      /><path
        d="M-24 -.2 l4 2 M-4 -5 l3 5 M12 6 l3 -4 m10 -10 l3 3 m10 7 2 -5"
        stroke="#e9a365"
        fill="none"
      />{/if}
  {:else if kind === 1}
    <path
      d={parsley}
      fill={skin ? "#ccb483" : "#f2e5bf"}
      stroke="#9f8860"
      stroke-width="1.7"
    />
    <path
      d="M-31 4 q13 -1 17 -4 m5 0 q13 -8 24 -10 M24 -15 l3 3 m5 16 3 -4"
      fill="none"
      stroke={skin ? "#aa8c61" : "#d4c098"}
      stroke-width="1.7"
    />
    <ellipse
      cx="39"
      cy="-4"
      rx="4"
      ry="9"
      fill="#dbc694"
      stroke="#aa956c"
      stroke-width="1.2"
    />
  {:else}
    <path
      d={bulb}
      fill={skin ? "#ac997e" : "#ede4c9"}
      stroke={skin ? "#806e55" : "#b3a184"}
      stroke-width="1.7"
    />
    <path
      d="M-12 -17 q10 7 18 2 m-19 -1 2 -4 m7 5 3 -4 M-18 9 q2 3 5 2 m13 7 4 -3 m11 -18 3 -2"
      fill="none"
      stroke={skin ? "#847158" : "#cfc2a3"}
    />
    {#if skin}<path
        d="M-22 4 q-4 3 -1 6 m10 6 q-3 7 -7 7 m20 -4 -3 8 m12 -8 4 5 m7 -15 q6 2 2 6"
        stroke="#8b795c"
        fill="none"
      />{/if}
  {/if}
{/snippet}

{#snippet leek(open = 0)}
  <!-- White leek with nested sheets, joined at the pale butt on the left. -->
  {#each [0, 1, 2] as i (i)}
    <g transform="rotate({(i - 1) * open * 24} -42 0)">
      <path
        d="M-43 -6 Q-9 -9 17 -10 L43 -13 L36 -4 L43 1 Q9 5 -40 8Z"
        fill={["#9cb474", "#cbd898", "#f0efcf"][i]}
        stroke="#91a278"
        stroke-width="1.3"
      />
      <path
        d="M-31 -1 Q-4 -3 35 -7"
        stroke="#d8e1b5"
        fill="none"
        stroke-width="1.4"
      />
    </g>
  {/each}
  <ellipse
    cx="-42"
    rx="4.7"
    ry="7.2"
    fill="#f2eed2"
    stroke="#b2b58b"
    stroke-width="1.4"
  />
{/snippet}
{#snippet ring()}
  <ellipse rx="12" ry="9" fill="#c6d39a" stroke="#819364" stroke-width="1.5" />
  <ellipse
    cy="-1.6"
    rx="11.4"
    ry="8.5"
    fill="#edebc5"
    stroke="#a8ba82"
    stroke-width="1.5"
  />
  <ellipse
    cy="-1.6"
    rx="7.1"
    ry="5.1"
    fill="none"
    stroke="#b4c58e"
    stroke-width="1.4"
  />
  <ellipse
    cy="-1.7"
    rx="3"
    ry="2.1"
    fill="#d5deb0"
    stroke="#b4c58e"
    stroke-width="1"
  />
{/snippet}

{#snippet strand(i: number, red = 0)}
  {@const col = i % 7 < 4 ? "#ef9a42" : i % 7 < 6 ? "#efdbac" : "#e5d7b8"}
  <path
    d="M-8 2 Q-4 -3 0 -1 T9 -2"
    fill="none"
    stroke={col}
    stroke-width="3.5"
  />
  {#if red > 0}<path
      d="M-8 2 Q-4 -3 0 -1 T9 -2"
      fill="none"
      stroke={i % 7 < 4 ? "#e38b40" : "#e6ab65"}
      stroke-width="3.2"
      opacity={red}
    />{/if}
{/snippet}
{#snippet spice(i: number)}
  {#if i < 8}<circle
      r="3"
      fill="#885d3b"
      stroke="#573f2e"
      stroke-width="1"
    /><circle cx="-.7" cy="-.7" r=".65" fill="#d5ac77" stroke="none" />
  {:else if i < 12}<g transform="scale(.7)">{@render bay()}</g>
  {:else}<circle
      r="1.9"
      fill="#39362c"
      stroke="#302c23"
      stroke-width=".7"
    />{/if}
{/snippet}

{#snippet topping(i: number, amount: number)}
  {#if amount > 0}
    <g transform="scale({Math.sqrt(amount)} {Math.sqrt(amount)})">
      <path
        d="M-21 -2 Q-21 -8 -12 -8 Q-6 -13 3 -9 Q13 -13 16 -7 Q24 -5 22 1 Q22 7 14 6 Q7 12 -2 6 Q-13 11 -16 5 Q-24 6 -21 -2Z"
        fill="#bb592f"
        stroke="#984729"
        stroke-width="1.3"
      />
      {#each [-13, -6, 2, 10, 14] as x, j (x)}<g
          transform="translate({x} {((i + j) % 3) * 3 - 4}) rotate({j * 16 -
            27}) scale(.59)">{@render strand(i + j, 1)}</g
        >{/each}
      {#if i % 3 === 1}<g transform="translate(-6 -.6) scale(.31)"
          >{@render ring()}</g
        >{/if}
    </g>
  {/if}
{/snippet}

{#snippet fishDish(omit = -1)}
  {@render tin()}
  {#each pieces as i (i)}
    {#if i !== omit}<g
        transform="translate({dishX[i % 3]} {i < 3 ? -12 : 12}) scale(.82 .67)"
        >{@render portion(i % 3, 1, 1)}{@render topping(i, 1)}</g
      >{/if}
  {/each}
{/snippet}
