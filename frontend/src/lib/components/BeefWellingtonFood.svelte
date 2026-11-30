<svelte:options namespace="svg" />

<script module lang="ts">
  import { ease } from "./ZucchiniKitchen.svelte";
  /** Whole tenderloin, from raw to seared; mustard is painted across the same contour. */
  export { fillet };
  /** A single slice of dry-cured ham, or the overlapping sheet made from six. */
  export { hamSlice, hamBed };
  /** Coarse mushroom duxelles; use the same material in the pan and in the wrapper. */
  export { duxelles };
  /** Flat cling film and its gathered, twisted form around the barrel. */
  export { filmSheet, filmWrap };
  /** Tenderloin tightly rolled in Parma ham before the outer pastry goes on. */
  export { hamRoll };
  /** Rolled sheet with visible laminated edges; yolk follows the exposed margins. */
  export { pastrySheet };
  /** Closed pastry with progressive glaze, shallow scores and oven browning. */
  export { parcel };
  /** Sliced face showing pastry, ham, duxelles, crust and the cooked tenderloin centre. */
  export { cutFace };
  /** Offset spreader; the rounded blade meets the food at the origin. */
  export { spreader };
  const beefShape =
    "M-63 2 C-65 -9 -54 -21 -33 -22 C-12 -25 8 -23 28 -21 Q51 -21 60 -13 Q66 -8 63 5 Q62 15 50 18 C24 20 -13 21 -36 21 Q-60 21 -63 2Z";
  const shell =
    "M-74 8 Q-76 -8 -63 -20 Q-52 -30 -35 -29 L36 -28 Q62 -27 71 -12 Q79 0 74 14 Q67 23 48 24 L-52 24 Q-67 23 -74 15Z";
  /** Blade contact positions along the pastry, shared with the scoring scene. */
  export const scores = [-59, -46, -33, -20, -7, 6, 19, 32, 45, 58];
  const flecks = Array.from({ length: 65 }, (_, i) => ({
    x: ((i * 37) % 109) - 54,
    y: ((i * 29) % 63) - 31,
    shape: i % 3,
  }));
</script>

{#snippet fillet(sear: number, mustard: number, id: string)}
  <path
    d={beefShape}
    fill={`hsl(${2 + 20 * sear} ${51 - 14 * sear}% ${46 - 13 * sear}%)`}
    stroke="#633d34"
  />
  <clipPath id={`${id}-beef`}><path d={beefShape} /></clipPath>
  <g clip-path={`url(#${id}-beef)`}>
    <path
      d="M-61 7 Q-26 16 1 11 Q43 8 66 0 L66 24 H-63Z"
      fill="#663b32"
      opacity=".55"
      stroke="none"
    />
    <path
      d="M-52 -9 q12 -9 25 -8 m8 0 q10 2 17 -1 m6 4 q13 -2 23 4 M-37 4 q17 -3 29 -1 M20 1 q11 1 17 -2"
      fill="none"
      stroke={sear > 0.5 ? "#b8855f" : "#e18e82"}
      stroke-width="2.3"
    />
    <path
      d="M-60 -3 q4 -4 9 -3 l10 -5 m49 -6 l14 3 6 -1"
      fill="none"
      stroke="#e9b8a5"
      opacity={1 - 0.75 * sear}
      stroke-width="1.5"
    />
    {#if mustard > 0}<g
        ><clipPath id={`${id}-mustard`}
          ><rect x="-66" y="-29" width={135 * mustard} height="55" /></clipPath
        >
        <g clip-path={`url(#${id}-mustard)`}
          ><path d={beefShape} fill="#c79d36" opacity=".85" /><path
            d="M-57 -6 q12 -7 33 -7 m7 3 q19 -4 36 0 m-32 9 q15 -2 35 -1 M-42 9 q18 -4 33 -1"
            fill="none"
            stroke="#ebc55d"
            stroke-width="2.1"
          /></g
        ></g
      >{/if}
  </g>
{/snippet}
{#snippet hamSlice()}
  <path
    d="M-26 -21 Q-15 -28 -6 -24 Q4 -26 15 -23 L23 -25 Q30 -22 25 -11 Q23 -4 27 9 Q30 21 21 24 Q12 25 3 22 Q-8 26 -20 22 L-24 23 Q-29 17 -26 7 Q-22 -4 -27 -13Z"
    fill="#d68b83"
    stroke="#9d625e"
    stroke-width="1.1"
  />
  <path
    d="M-23 -20 Q-13 -23 -6 -20 Q-11 -7 -12 6 Q-9 12 -12 17 Q-17 20 -22 19 Q-18 7 -21 0Z M13 -21 Q18 -23 23 -20 Q19 -8 24 6 Q26 16 20 20 Q16 21 14 18 Q18 6 14 -1 Q10 -9 13 -21Z"
    fill="#f4caba"
    stroke="none"
  />
  <path
    d="M-4 -21 q5 8 -1 16 t2 18 M6 -9 q4 10 1 22"
    fill="none"
    stroke="#b66868"
    stroke-width="1.5"
  />
{/snippet}
{#snippet hamBed(placed: number)}
  {#each [0, 1, 2, 3, 4, 5] as i (i)}
    {@const f = ease(placed, i, i + 0.82)}
    {#if f > 0}<g
        transform="translate({((i % 3) - 1) * 42 + 37 * (1 - f)} {(i < 3
          ? -15
          : 14) -
          65 * (1 - f)}) rotate({(i % 2 ? 3 : -3) + 16 * (1 - f)})"
        opacity={Math.min(1, f * 4)}>{@render hamSlice()}</g
      >{/if}
  {/each}
{/snippet}
{#snippet duxelles(dry = 1)}
  <path
    d="M-61 -24 Q-56 -32 -37 -30 L-28 -33 Q-11 -31 -4 -32 Q9 -33 21 -31 L35 -32 Q48 -32 59 -27 L62 -21 Q59 -12 63 -1 L62 13 Q65 23 59 27 Q51 32 37 29 Q26 33 12 30 Q-2 34 -12 30 Q-32 32 -41 29 Q-54 32 -60 25 Q-64 19 -61 11 Q-65 0 -62 -7Z"
    fill={`hsl(32 24% ${49 - 18 * dry}%)`}
    stroke="#5d4a3c"
    stroke-width="1.4"
  />
  {#each flecks as f (f)}<path
      transform="translate({f.x} {f.y * 0.87})"
      d={f.shape === 0
        ? "M-2 0 l2 -2 3 1 -1 2Z"
        : f.shape === 1
          ? "M-2 -1 l3 -.6 1.5 2 -3 .3Z"
          : "M-1 -2 l3 1 -1 2 -3 -.5Z"}
      fill={f.shape === 0 ? "#ab9274" : f.shape === 1 ? "#594639" : "#79644e"}
      stroke="none"
    />{/each}
{/snippet}
{#snippet filmSheet()}
  <path
    d="M-110 -40 l17 -3 34 1 51 -2 43 2 65 -1 15 80 -37 3 -55 -2 -67 2 -62 -1Z"
    fill="#bfe1e6"
    fill-opacity=".35"
    stroke="#bcd8db"
    stroke-width="1.3"
  />
  <path
    d="M-91 -36 l-10 18 m6 -8 -5 16 m161 -27 l14 3 20 -4 m-2 53 5 10 m-145 8 -38 -3"
    fill="none"
    stroke="#edf9f7"
    stroke-width="1.6"
  />
{/snippet}
{#snippet hamRoll()}
  <path
    d="M-70 -4 Q-69 -20 -51 -22 Q-18 -26 19 -24 Q53 -24 63 -18 Q72 -12 69 6 Q65 19 52 21 L-48 21 Q-68 20 -70 6Z"
    fill="#c78378"
    stroke="#975951"
  />
  <g fill="none" stroke-linecap="round">
    <path
      d="M-52 -19 q-10 18 -1 37 M-30 -21 q9 10 6 22 l4 17 M-6 -23 q-7 12 -2 22 l-1 19 M19 -21 q12 9 10 21 l2 17 M48 -21 q-4 9 3 19 l-2 19"
      stroke="#f1cbb6"
      stroke-width="4.3"
    />
    <path
      d="M-47 -17 q7 5 5 17 M-17 -17 q4 4 5 8 M6 -19 q8 9 5 18 M35 3 q-2 9 4 12"
      stroke="#aa6861"
      stroke-width="1.5"
    />
  </g>
{/snippet}
{#snippet filmWrap(twist: number)}
  <path
    d="M-73 -17 Q-63 -29 -42 -26 Q4 -28 55 -24 Q68 -23 72 -12 L75 5 Q72 22 57 24 L-48 25 Q-70 25 -75 11Z"
    fill="#d0e8ed"
    fill-opacity=".28"
    stroke="#c2dad9"
    stroke-width="1.7"
  />
  {#each [-1, 1] as s (s)}<g transform="scale({s} 1)">
      <path
        d="M67 -14 L{80 + 4 * twist} {-7 + 5 * twist} L{99 - 3 * twist} {-14 +
          5 * twist} L98 {13 - 5 * twist} L83 {8 - 7 * twist} L69 14Z"
        fill="#ccdee1"
        fill-opacity=".7"
        stroke="#a4babc"
        stroke-width="1.3"
      />
      <path
        d="M73 -8 l10 8 14 -5 m-24 12 11 -7 11 4 M80 -3 l5 5 m-2 -6 4 5"
        fill="none"
        stroke="#f3fffd"
        stroke-width="1.4"
      />
    </g>{/each}
  <path
    d="M-63 -9 l11 -9 54 -3 M-38 17 l62 -1 29 -8"
    fill="none"
    stroke="#eefbf9"
    stroke-width="2"
    opacity=".88"
  />
{/snippet}
{#snippet pastrySheet(wet = 0)}
  <path
    d="M-94 -39 L88 -40 102 37 99 40 -105 40Z"
    fill="#d3b48b"
    stroke="#a28764"
    stroke-width="1.6"
  />
  <path
    d="M-95 -42 Q-43 -44 0 -42 L87 -43 Q91 -43 91 -39 L102 34 Q104 38 98 37 L-103 37 Q-106 37 -104 32Z"
    fill="#f0d9b1"
    stroke="#b3966f"
    stroke-width="1.5"
  />
  {#if wet > 0}<path
      d="M-98 31 L-90 -36 85 -37 97 31Z"
      pathLength="1"
      stroke-dasharray="{wet} 1"
      fill="none"
      stroke="#e0af4f"
      stroke-width="6"
    />{/if}
{/snippet}
{#snippet scoreLine(x: number, f: number, bake = 0)}
  {@const y = -23 + Math.max(0, Math.abs(x) - 43) * 0.35}
  <path
    d="M{x - 4} {y} q8 6 10 19"
    pathLength="1"
    stroke-dasharray="{f} 1"
    fill="none"
    stroke={bake > 0.45 ? "#985c33" : "#b58e5b"}
    stroke-width={1.6 + 1.7 * bake}
  />
  {#if bake > 0}<path
      d="M{x - 5} {y + 1} q8 6 9 17"
      fill="none"
      stroke="#f7cb80"
      stroke-width="1.4"
      opacity={bake}
    />{/if}
{/snippet}
{#snippet parcel(glaze: number, scored: number, bake: number, id: string)}
  <path
    d={shell}
    fill={`hsl(${40 - 12 * bake} ${61 + 11 * bake}% ${83 - 30 * bake}%)`}
    stroke={`hsl(30 41% ${56 - 22 * bake}%)`}
    stroke-width="2"
  />
  <clipPath id={`${id}-shell`}><path d={shell} /></clipPath>
  <g clip-path={`url(#${id}-shell)`}>
    {#if glaze > 0}<g
        ><clipPath id={`${id}-glaze`}
          ><rect x="-77" y="-35" width={155 * glaze} height="65" /></clipPath
        ><g clip-path={`url(#${id}-glaze)`}>
          <path
            d={shell}
            fill={`hsl(${42 - 12 * bake} 76% ${74 - 29 * bake}%)`}
            stroke="none"
          /><path
            d="M-59 -13 q13 -9 29 -10 l23 -.5 m14 1 22 1 m8 0 10 2"
            fill="none"
            stroke={`hsl(44 79% ${85 - 24 * bake}%)`}
            stroke-width="3.7"
          />
        </g></g
      >{/if}
    <path
      d="M-76 9 Q-63 19 -44 18 L50 18 Q69 16 77 5 L74 24 H-72Z"
      fill="#aa7943"
      fill-opacity={0.18 + 0.28 * bake}
      stroke="none"
    />
    {#each scores as x, i (x)}{#if scored > i}{@render scoreLine(
          x,
          Math.min(1, scored - i),
          bake,
        )}{/if}{/each}
    <path
      d="M-71 15 q8 5 15 5 M52 19 q10 -1 15 -6"
      fill="none"
      stroke="#d8af76"
      stroke-width="1.4"
    />
  </g>
{/snippet}
{#snippet cutFace()}
  <path
    d="M-13 12 Q-18 2 -14 -12 Q-11 -26 -2 -27 Q8 -28 13 -12 Q19 2 14 15 Q11 23 2 23 Q-8 24 -13 12Z"
    fill="#edc47f"
    stroke="#8d5c36"
    stroke-width="1.4"
  />
  <path
    d="M-11 11 Q-15 -4 -9 -18 Q-3 -28 4 -20 Q13 -10 12 8 Q12 19 3 20 Q-6 21 -11 11Z"
    fill="#cb8b76"
    stroke="#ad795b"
    stroke-width="1"
  />
  <path
    d="M-9 11 Q-13 -2 -8 -16 Q-4 -23 2 -19 Q10 -11 10 6 Q10 18 2 18 Q-4 18 -9 11Z"
    fill="#655343"
    stroke="none"
  />
  <path
    d="M-7 8 Q-11 -3 -6 -14 Q-3 -20 2 -16 Q8 -10 8 5 Q9 15 2 15 Q-4 16 -7 8Z"
    fill="#bc8479"
    stroke="#805345"
    stroke-width="2.3"
  />
  <path
    d="M-4 -10 q4 4 4 12 m2 2 1 5 M-12 0 q0 9 3 14"
    stroke="#e7b69a"
    fill="none"
    stroke-width="1.15"
  />
{/snippet}
{#snippet spreader()}
  <path
    d="M-6 0 Q-10 -2 -7 -6 L25 -21 28 -19 20 -13 0 0Z"
    fill="#ced7d3"
    stroke="#728484"
    stroke-width="1.6"
  />
  <path
    d="M23 -19 l6 -6 7 -2"
    fill="none"
    stroke="#a7b6b3"
    stroke-width="4"
  /><path
    d="M32 -27 l30 -15 q6 -2 7 3 q1 3 -4 5 l-29 15Z"
    fill="#93694d"
    stroke="#654d3c"
    stroke-width="1.6"
  />
{/snippet}
