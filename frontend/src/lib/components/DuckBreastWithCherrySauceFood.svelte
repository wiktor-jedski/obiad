<svelte:options namespace="svg" />

<script module lang="ts">
  import { ease, part } from "./ZucchiniKitchen.svelte";
  import { sites } from "./MejadraKitchen.svelte";
  import { shaker } from "./TongsAndShaker.svelte";

  export {
    breast,
    piece,
    cherry,
    thyme,
    spicePass,
    fat,
    gravy,
    ripples,
    onionBit,
  };
  export const breasts = [
    { x: 99, y: 113 },
    { x: 214, y: 124 },
  ];
  export const panBreasts = [
    { x: 101, y: 115 },
    { x: 186, y: 125 },
  ];
  // Each line is a shallow stroke in the skin, not a cut through the fillet.
  export const scores = [
    [-41, 7, -24, -17],
    [-31, 14, -6, -21],
    [-13, 17, 13, -18],
    [6, 14, 28, -14],
    [24, 9, 38, -8],
    [-36, -9, -18, 15],
    [-23, -17, 2, 16],
    [-6, -20, 17, 12],
    [13, -16, 30, 7],
    [30, -10, 38, 0],
  ];
  const body =
    "M-48 1 C-48 -12 -36 -22 -21 -24 C-3 -28 17 -21 29 -15 C40 -10 48 -8 51 -2 Q54 4 44 9 C29 15 11 22 -8 24 C-28 26 -49 19 -48 1Z";
  const cap =
    "M-46 -1 C-46 -13 -34 -21 -19 -23 C-1 -26 18 -19 30 -14 Q46 -8 49 -3 Q50 2 41 6 C24 12 7 19 -12 19 Q-41 22 -46 -1Z";
  const pores = [
    [-32, -9],
    [-21, -16],
    [-8, -13],
    [9, -11],
    [23, -7],
    [31, -3],
    [-38, 3],
    [-26, 10],
    [-13, 12],
    [7, 10],
    [21, 4],
    [-5, 1],
  ];
  export const edges = [-51, -34, -19, -4, 11, 26, 39, 54];
  // Top of the skin and underside of the flesh at each cross-section.
  const top = [-4, -19, -23, -24, -20, -16, -10, -1];
  const base = [5, 20, 24, 24, 21, 15, 11, 4];
  export const onionSites = sites(38);
  export const cherrySites = sites(13);
  export const plum = "#862e42";
</script>

{#snippet breast(
  skin = true,
  score = 0,
  brown = 0,
  fleshBrown = 0,
  salted = 0,
  peppered = 0,
)}
  <path
    d={body}
    fill={skin
      ? `hsl(${349 + 38 * fleshBrown} ${37 - 5 * fleshBrown}% ${45 - 15 * fleshBrown}%)`
      : `hsl(${42 - 18 * brown} ${53 + 6 * brown}% ${83 - 49 * brown}%)`}
    stroke="#704736"
    stroke-width="2"
  />
  {#if skin}
    <path
      d={cap}
      fill={`hsl(${41 - 14 * brown} ${58 + 3 * brown}% ${83 - 34 * brown}%)`}
      stroke={`hsl(${37 - 13 * brown} 39% ${56 - 25 * brown}%)`}
      stroke-width="1.5"
    />
    <path
      d="M-42 -4 Q-36 -18 -20 -19 M-34 12 q9 5 19 3"
      fill="none"
      stroke={`hsl(${48 - 10 * brown} 70% ${92 - 24 * brown}%)`}
      stroke-width="2.3"
    />
    {#each pores as pt, i (pt)}<path
        d="M{pt[0]} {pt[1]} l2.2 -.65"
        stroke={`hsl(${34 - 8 * brown} 40% ${69 - 31 * brown}%)`}
        stroke-width="1.3"
      />{/each}
    {#each scores as l, i (l)}
      {#if score > i}
        <path
          d="M{l[0]} {l[1]} L{l[2]} {l[3]}"
          stroke={brown > 0.4 ? "#784626" : "#bc9472"}
          stroke-width={1.6 + brown * 0.6}
          pathLength="1"
          stroke-dasharray="{part(score - i)} 2"
        />
        <path
          d="M{l[0] + 1} {l[1] + 0.5} L{l[2] + 1} {l[3] + 0.5}"
          stroke={brown > 0.4 ? "#e4aa59" : "#fff1c8"}
          stroke-width=".9"
          pathLength="1"
          stroke-dasharray="{part(score - i)} 2"
        />
      {/if}
    {/each}
  {:else}
    <path
      d={cap}
      fill={`hsl(${349 + 34 * fleshBrown} ${41 - 3 * fleshBrown}% ${51 - 19 * fleshBrown}%)`}
      stroke="#78413c"
      stroke-width="1.35"
    />
    <path
      d="M-38 -3 Q-24 -13 -7 -12 M-32 7 Q-13 -6 15 -7 M-20 13 Q-1 1 25 -2 M14 7 l15 -6"
      stroke={`hsl(${355 + 33 * fleshBrown} 44% ${69 - 21 * fleshBrown}%)`}
      fill="none"
      stroke-width="1.9"
    />
  {/if}
  {#each pores as pt, i (pt)}
    {#if salted > (i + 0.1) / pores.length}<path
        d="M{pt[0] - 1} {pt[1] - 1} l1 -1.5 1.5 1.2 -1 1.1Z"
        fill="#fff7de"
        stroke="#b6a48b"
        stroke-width=".45"
      />{/if}
    {#if peppered > (i + 0.1) / pores.length}<circle
        cx={pt[0] + 2}
        cy={pt[1] + 1.6}
        r="1.15"
        fill="#49372b"
        stroke="none"
      />{/if}
  {/each}
{/snippet}

{#snippet piece(id: string, i: number, open: number)}
  <clipPath {id}
    ><rect
      x={edges[i]}
      y="-29"
      width={edges[i + 1] - edges[i]}
      height="59"
    /></clipPath
  >
  <g clip-path="url(#{id})">{@render breast(true, 10, 1, 1, 1, 1)}</g>
  {@const last = i === edges.length - 2}
  {@const k = last ? i : i + 1}
  {@const width = (last ? -1 : 1) * open * (i === 0 ? 6 : 8)}
  <g
    transform="translate({edges[k]} {top[k]}) scale({width} {(base[k] -
      top[k]) /
      36})"
    opacity={open}
  >
    <path
      d="M0 0 Q.75 2 1 13 Q1.28 26 .55 34 Q.25 37 0 36Z"
      fill="#cc9b84"
      stroke="none"
    />
    <path
      d="M.08 4 Q.67 6 .8 14 Q1 24 .56 31 Q.34 34 .08 33Z"
      fill="#dfb1a3"
      stroke="none"
    />
    <path
      d="M.16 10 l.37 5 m-.35 5 .4 5"
      fill="none"
      stroke="#c69689"
      stroke-width=".9"
      vector-effect="non-scaling-stroke"
    />
    <path
      d="M0 .6 Q.52 1.5 .68 7"
      fill="none"
      stroke="#dbaf64"
      stroke-width="2.1"
      vector-effect="non-scaling-stroke"
    />
  </g>
{/snippet}

{#snippet spicePass(
  t: number,
  x0: number,
  x1: number,
  y0: number,
  y1: number,
  pepper: boolean,
)}
  {@const x = x0 + (x1 - x0) * ease(t, 0.1, 0.79)}
  {@const y = y0 + (y1 - y0) * ease(t, 0.1, 0.79)}
  {@const on = ease(t, 0, 0.1) - ease(t, 0.87, 1)}
  {#if on > 0}
    <g transform="translate(0 {-18 * (1 - on)})" opacity={on}
      >{@render shaker(x, pepper, t)}</g
    >
    {#each [0, 1, 2, 3, 4, 5, 6, 7, 8] as i (i)}
      {@const f = (t * 4 + i / 9) % 1}
      {#if t > 0.09 && t < 0.88}<circle
          cx={x + Math.sin(i * 12) * 3 + ((i % 3) - 1) * f * 8}
          cy={64 + (y - 64) * f * f}
          r={pepper ? 1.24 : 1.55}
          fill={pepper ? "#423329" : "#fff3d4"}
          stroke={pepper ? "none" : "#baa68d"}
          stroke-width=".45"
        />{/if}
    {/each}
  {/if}
{/snippet}

{#snippet fat(amount: number)}
  {#if amount > 0}
    <g transform="translate(145 120) scale({Math.sqrt(amount)})">
      <path
        d="M-88 -1 Q-79 -17 -53 -18 Q-14 -32 18 -21 Q51 -26 78 -10 Q98 0 76 12 Q47 25 17 20 Q-10 34 -43 21 Q-84 19 -88 -1Z"
        fill="#cf9d54"
        fill-opacity=".87"
        stroke="#d7b575"
        stroke-width="1.2"
      />
      <path
        d="M-74 -3 q4 -6 15 -8 m8 23 q10 4 20 2 m42 2 q21 3 35 -7"
        fill="none"
        stroke="#f3d996"
        stroke-width="2.05"
      />
    </g>
  {/if}
{/snippet}
{#snippet onionBit(soft = 0)}
  <path
    d="M-3.8 -1.8 l3.6 -2.6 4 1.8 -.1 4.7 -3.4 1.3 -4.1 -1.1Z"
    fill={`hsl(${314 + 18 * soft} ${38 - 6 * soft}% ${83 - 13 * soft}%)`}
    stroke={`hsl(${321 + 9 * soft} 28% ${44 + 4 * soft}%)`}
    stroke-width="1.1"
  />
  <path
    d="M-3.6 -1.7 l3.7 1.6 3.2 -2 M.1 -.1 v3.1"
    fill="none"
    stroke={soft ? "#b5858d" : "#bb87ad"}
    stroke-width=".85"
  />
{/snippet}
{#snippet cherry(cooked = 0)}
  <path
    d="M-8 -3 Q-6 -8 -2 -6 Q0 -4 3 -6 Q8 -8 10 -2 Q11 5 5 9 Q0 12 -5 8 Q-11 5 -8 -3Z"
    fill={`hsl(${346 + 6 * cooked} 54% ${40 - 10 * cooked}%)`}
    stroke="#682637"
    stroke-width="1.3"
  />
  <path
    d="M-4 -1 q3 4 7 -1 q-3 -4 -7 1Z"
    fill="#622438"
    stroke="#c56d79"
    stroke-width=".85"
  /><path
    d="M-6 2 q.1 3 3 4"
    fill="none"
    stroke="#dc8290"
    stroke-width="1.45"
  />
{/snippet}
{#snippet thyme()}
  <path d="M-4 3 l8 -6" fill="none" stroke="#4b653a" stroke-width="1" /><path
    d="M-3 2 q-3 -5 1 -4 l1 3 q1 -6 4 -5 l-1 4 q5 -2 5 1 l-5 1 q-2 3 -5 1Z"
    fill="#77894e"
    stroke="#526a41"
    stroke-width=".6"
  />
{/snippet}
{#snippet gravy(liquid: number, cooked: number, thick = 0)}
  {#if liquid > 0}
    <g
      transform="translate(146 120) scale({Math.sqrt(liquid)} {Math.sqrt(
        liquid,
      )})"
    >
      <ellipse
        rx={90 - 4 * cooked}
        ry={25 - 3 * cooked}
        fill={`hsl(${349 + 5 * cooked} ${48 + 3 * cooked}% ${43 - 11 * cooked - 3 * thick}%)`}
        stroke="#7c4148"
        stroke-width="1.3"
      />
      <path
        d="M-73 -3 q13 -9 30 -9 M6 16 q15 1 26 -2 m17 -1 13 -4"
        stroke="#d58b8c"
        opacity={0.55 + 0.33 * thick}
        stroke-width={1.5 + thick}
        fill="none"
      />
    </g>
  {/if}
{/snippet}
{#snippet ripples(t: number, heat: number)}
  {#each [[-64, -5], [-42, 12], [-21, -15], [3, 9], [26, -4], [45, 10], [60, -7]] as xy, i (xy)}
    {@const f = (2.7 * t + 0.33 * i) % 1}
    <g
      transform="translate({146 + xy[0]} {120 + xy[1]})"
      opacity={heat * Math.sin(Math.PI * f) * 0.9}
    >
      <ellipse
        rx={1.6 + 2 * f}
        ry={0.9 + 1.4 * f}
        stroke="#f2bab1"
        fill="#ab5963"
        stroke-width="1"
      />
    </g>
  {/each}
{/snippet}
