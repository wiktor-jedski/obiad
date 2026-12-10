<svelte:options namespace="svg" />

<script module lang="ts">
  import { steam } from "./PierogiFood.svelte";
  import { mix } from "./ZucchiniKitchen.svelte";
  import { pot, bay } from "./OssobucoFood.svelte";
  export { roast, cube, carrot, coin, kettle, stew, seasonSpecks };
  export const water = "#a4cece";
  /** Common outline for the carrot flesh and peel. */
  export const carrotOutline =
    "M0 1 Q8 -2 23 -4 Q75 -14 124 -14 Q137 -15 139 -3 Q142 11 130 14 Q83 13 29 6 Q7 4 0 1Z";
  export const meats = [
    [107, 84],
    [144, 81],
    [182, 81],
    [212, 90],
    [125, 96],
    [164, 92],
    [93, 101],
    [145, 107],
    [196, 104],
  ];
  export const roots = [
    [123, 82],
    [167, 83],
    [187, 95],
    [111, 96],
    [137, 100],
    [173, 108],
  ];
  const flecks = Array.from({ length: 28 }, (_, i) => {
    const a = i * 2.4,
      r = Math.sqrt((i + 0.5) / 28);
    return [160 + 83 * r * Math.cos(a), 94 + 17 * r * Math.sin(a)];
  });
</script>

{#snippet roast()}
  <path
    d="M80 103 Q80 95 93 91 Q112 84 136 89 Q161 83 180 89 Q216 84 232 95 L237 123 Q239 135 229 140 Q206 149 177 144 Q140 149 112 142 Q90 145 82 133Z"
    fill="#ac584d"
  />
  <path
    d="M80 104 Q78 95 92 90 Q111 83 136 88 Q161 82 181 88 Q212 82 230 91 Q242 99 235 116 Q233 128 218 132 Q195 137 174 132 Q150 137 125 130 Q100 135 83 121Z"
    fill="#bf685c"
  />
  <g fill="none" stroke-linecap="round">
    <path
      d="M83 106 Q97 110 107 103 Q125 92 137 96 Q150 101 165 94 M100 127 Q119 122 131 111 Q137 104 144 106 M147 131 Q159 115 174 116 Q191 117 197 109 Q210 95 228 97"
      stroke="#e9b6a1"
      stroke-width="3.2"
    />
    <path
      d="M91 99 q7 2 15 -3 m8 16 q9 -4 13 -9 m28 12 q9 -7 17 -8 m38 16 13 -7 m-60 16 9 -5"
      stroke="#d58b7a"
      stroke-width="1.7"
    />
    <path
      d="M89 130 q14 7 28 5 m67 5 19 -1"
      stroke="#913f38"
      stroke-width="1.8"
    />
  </g>
{/snippet}

{#snippet cube(brown: number, depth = 0)}
  {@const h = 8 * (1 - depth)}
  <path
    d="M-14 -4 L-3 -10 Q-1 -11 2 -10 L14 -7 L14 {h + 1} L4 {h + 7} Q2 {h +
      8} -1 {h + 7} L-13 {h + 4}Z"
    fill="#a6594c"
    stroke="#703f35"
    stroke-width="1.6"
  />
  <path
    d="M-14 -4 L-3 -10 Q-1 -11 2 -10 L14 -7 L14 {h + 1} L4 {h + 7} Q2 {h +
      8} -1 {h + 7} L-13 {h + 4}Z"
    fill="#804a34"
    stroke="none"
    opacity={brown}
  />
  <path
    d="M-14 -4 L-4 -11 Q-1 -12 2 -11 L13 -8 L15 -5 L4 2 L-2 2 L-13 -1Z"
    fill="#cb7768"
    stroke="#854b40"
    stroke-width="1.2"
  />
  <path
    d="M-14 -4 L-4 -11 Q-1 -12 2 -11 L13 -8 L15 -5 L4 2 L-2 2 L-13 -1Z"
    fill="#ad6b42"
    stroke="none"
    opacity={brown}
  />
  <path
    d="M-9 -4 q4 -4 9 -3 l5 -2 M3 3 l0 {h + 2}"
    fill="none"
    stroke="#edb6a0"
    stroke-width="1.5"
    opacity={1 - brown}
  />
  <path
    d="M-9 -5 l5 -3 3 1 m5 2 5 -2 M3 3 l0 {h + 2} m-12 -1 4 2"
    fill="none"
    stroke="#5d392a"
    stroke-width="1.7"
    opacity={brown}
  />
  <path
    d="M-6 -6 q4 -2 7 -2"
    fill="none"
    stroke="#dc9a66"
    stroke-width="1.7"
    opacity={brown}
  />
{/snippet}

{#snippet carrot()}
  <path d={carrotOutline} fill="#f2a24f" stroke="#ab6234" stroke-width="1.6" />
  <path
    d="M17 0 Q74 -10 116 -10 M49 -2 l3 2 m24 -5 1 4 m21 6 3 -3 m12 -8 2 4"
    fill="none"
    stroke="#ffd191"
    stroke-width="1.8"
  />
  <ellipse
    cx="132"
    rx="6.3"
    ry="13.3"
    fill="#ea9342"
    stroke="#ac6735"
    stroke-width="1.2"
  /><ellipse cx="133" rx="2.3" ry="6.4" fill="#edaa55" stroke="none" />
{/snippet}
{#snippet coin()}
  <path
    d="M-10 -2 Q-10 -8 -2 -9 Q7 -11 11 -4 L12 1 Q13 7 4 9 Q-5 12 -9 5Z"
    fill="#d67934"
    stroke="#9f592f"
    stroke-width="1.2"
  />
  <ellipse
    cy="-2"
    rx="10.8"
    ry="6.6"
    fill="#f0a049"
    stroke="#a86634"
    stroke-width="1.1"
  /><ellipse cy="-2" rx="5.1" ry="3.1" fill="#df8335" stroke="none" />
{/snippet}

<!-- Glass kettle with its pouring lip at local (−66, −42). A changing waterline is visible through the glass. -->
{#snippet kettle(
  fill: number,
  boiling: number,
  t: number,
  id: string,
  tilt = 0,
)}
  {@const body =
    "M-42 -45 Q-12 -55 33 -46 Q41 -33 46 10 Q49 34 37 40 Q2 49 -38 40 Q-48 38 -48 25 Q-50 -7 -42 -45Z"}
  {@const line = mix(46 + 15 * tilt, -14, fill)}
  <path
    d="M34 -36 Q68 -45 66 -16 Q66 10 43 23 L39 13 Q56 -1 56 -16 Q57 -29 38 -23Z"
    fill="#55666a"
  />
  <path
    d="M-42 -37 L-66 -42 Q-64 -33 -52 -20 L-47 -9 L-36 -14Z"
    fill="#b8d0ce"
  />
  <path d={body} fill="#d2e0d9" />
  <clipPath {id}><path d={body} /></clipPath>
  <g clip-path={`url(#${id})`}>
    <path
      d="M-95 {line} Q-25 {line + 3} -2 {line} T95 {line} V110 H-95Z"
      transform="rotate({43 * tilt})"
      fill={water}
      stroke="#619b9e"
      stroke-width="1.5"
    />
    {#each [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13] as i (i)}
      {@const rise = (t * 3 + i * 0.37) % 1}
      <circle
        cx={-34 + ((i * 19) % 68) + 1.4 * Math.sin(rise * 8 + i)}
        cy={36 - (35 - line) * rise}
        r={1.4 + rise * 2.2}
        fill="none"
        stroke="#eff8ec"
        stroke-width="1.4"
        opacity={boiling *
          (1 - 0.5 * rise) *
          (1 - tilt) *
          Math.min(1, fill * 2)}
      />
    {/each}
  </g>
  <path
    d="M-40 -46 Q-4 -58 31 -48 L36 -44 Q-5 -41 -41 -41Z M-47 32 Q-13 42 46 32 L44 42 Q1 53 -45 43Z"
    fill="#536266"
  />
  <path d="M-18 -49 q1 -6 15 -7 q8 0 9 5" fill="#788b89" />
  <path
    d="M18 -28 h9 m-7 12 h8 m-7 13 h8 m-7 12 h8 M-34 -25 l-3 24"
    stroke="#6e9290"
    fill="none"
    stroke-width="2"
  />
  {#if fill > 0.9}<text
      x="3"
      y="-12"
      text-anchor="end"
      font-size="10"
      font-family="sans-serif"
      font-weight="bold"
      stroke="none"
      fill="#33575a">700 ml</text
    >{/if}
  <g transform="translate(-59 -45) scale(.74)">{@render steam(t, boiling)}</g>
{/snippet}

{#snippet seasonSpecks(n: number, color: string, radius: number)}
  {#each flecks as xy, i (xy)}
    {#if i < n}<ellipse
        cx={xy[0]}
        cy={xy[1]}
        rx={radius}
        ry={radius * 0.65}
        transform="rotate({i * 31} {xy[0]} {xy[1]})"
        fill={color}
        stroke="none"
      />{/if}
  {/each}
{/snippet}

{#snippet stew(
  level: number,
  rich: number,
  additions: number,
  motion = 0,
  serving = false,
)}
  {@render pot("#795940")}
  <ellipse
    cx="160"
    cy="94"
    rx={93 * level ** 0.4}
    ry={23 * level ** 0.4}
    fill="#b0744d"
    stroke="none"
  />
  <ellipse
    cx="160"
    cy="94"
    rx={93 * level ** 0.4}
    ry={23 * level ** 0.4}
    fill="#82482f"
    stroke="none"
    opacity={rich}
  />
  {#each flecks as xy, i (xy)}
    {#if level > (0.37 * i) / 28}<path
        d="M-2.7 -.6 l2.9 -1 2.2 1.6 -3.4 1.3Z"
        fill="#d39a61"
        stroke="none"
        opacity={0.88 - 0.48 * rich}
        transform="translate({mix(131, xy[0], Math.min(1, level / 0.37))} {mix(
          94,
          xy[1],
          Math.min(1, level / 0.37),
        )}) rotate({i * 33})"
      />{/if}
  {/each}
  {#each meats as xy, i (xy)}
    {#if !serving || (i !== 4 && i !== 5)}
      {@const waterline = 19 - 16 * level}
      <g
        transform="translate({xy[0] +
          4 * Math.sin(motion) * Math.cos(i)} {xy[1] +
          2 * Math.sin(motion) * Math.sin(i)}) rotate({((i % 3) - 1) *
          11}) scale(.98 .83)"
      >
        <svg
          x="-17"
          y="-14"
          width="34"
          height={waterline + 14}
          overflow="hidden"
          ><g transform="translate(17 14)">{@render cube(1)}</g></svg
        >
        {#if level > 0.55}<path
            d="M-12 {waterline} q7 2 15 .2 t10 -.6"
            fill="none"
            stroke="#d59b67"
            stroke-width="1.5"
            opacity={(level - 0.55) * 1.8}
          />{/if}
      </g>
    {/if}
  {/each}
  {#if level > 0}
    <g fill="none" stroke="#d2915d" opacity={level * 0.86} stroke-width="1.3"
      ><path
        d="M81 93 q4 -3 10 -2 m50 9 q6 2 12 0 m45 -13 q8 -1 13 2 m-34 20 q7 1 13 -2"
      /></g
    >
  {/if}
  {#if additions > 0}
    {#each roots as xy, i (xy)}
      {#if additions >= (i + 1) / 7 && (!serving || i !== 3)}<g
          transform="translate({xy[0]} {xy[1]}) rotate({i * 23 -
            41}) scale(.7 .66)">{@render coin()}</g
        >{/if}
    {/each}
    {#if additions >= 1}
      <g transform="translate(181 87) rotate(-23) scale(.8)">{@render bay()}</g>
      {#each [[100, 94], [177, 98]] as xy (xy)}<circle
          cx={xy[0]}
          cy={xy[1]}
          r="3"
          fill="#554534"
          stroke="#48382a"
          stroke-width="1"
        /><circle
          cx={xy[0] - 0.8}
          cy={xy[1] - 0.8}
          r=".8"
          fill="#ae8962"
          stroke="none"
        />{/each}
    {/if}
  {/if}
{/snippet}
