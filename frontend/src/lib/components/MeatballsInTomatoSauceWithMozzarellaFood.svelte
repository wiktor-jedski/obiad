<svelte:options namespace="svg" />

<script module lang="ts">
  import { mince } from "./CabbageRollFood.svelte";
  import { sites } from "./MejadraKitchen.svelte";
  import { dish } from "./PorkChopsInMustardCreamSauceFood.svelte";
  import { seasoningBit } from "./ChiliConCarneFood.svelte";
  import { spoon, part, mix, ease } from "./ZucchiniKitchen.svelte";
  import { shaker } from "./TongsAndShaker.svelte";

  export { bread, mixture, meatball, cheese, casserole, scatter };
  export const portions = [
    [108, 114],
    [161, 108],
    [214, 114],
    [82, 130],
    [133, 133],
    [187, 133],
    [237, 130],
  ];
  export const sauceColor = "#cf6347";
  const crumbs = sites(28);
  const spice = sites(19);
  const surface =
    "M-15 1 Q-16 -7 -12 -10 Q-11 -15 -5 -15 Q0 -19 6 -15 Q12 -16 14 -9 Q19 -5 16 2 Q17 9 10 11 Q5 15 -2 13 Q-12 14 -15 7Z";
</script>

{#snippet bread(wet: number)}
  <path
    d="M-36 3 C-38 -8 -29 -20 -17 -24 Q-4 -31 11 -26 Q31 -24 36 -8 Q42 7 28 15 Q8 25 -17 20 Q-33 18 -36 3Z"
    fill={`hsl(${34 - 5 * wet} 62% ${64 - 10 * wet}%)`}
    stroke="#91613d"
  />
  <path
    d="M-35 3 Q-19 18 2 17 Q22 17 36 4 Q31 17 16 19 Q-4 24 -22 18 Q-32 16 -35 3Z"
    fill="#b57e4e"
    stroke="none"
  />
  <path
    d="M-26 -9 Q-19 -21 -7 -21 Q-10 -13 -24 -8Z M-9 -6 Q-2 -18 13 -19 Q8 -10 -6 -5Z M9 -3 Q18 -13 27 -12 Q24 -4 12 -1Z"
    fill="#f1d6a5"
    stroke="#ba8c59"
    stroke-width="1.3"
  />
  <path
    d="M-25 5 l1 .3 m8 5 1 -.4 m12 0 1 .5 m12 -4 1 -.3 m9 0 1 -.4"
    stroke="#966e4c"
    stroke-width="2"
  />
{/snippet}

{#snippet mixture(blended: number, turn = 0)}
  <path
    d="M-55 0 Q-58 -8 -46 -10 Q-42 -19 -31 -17 Q-22 -24 -12 -20 Q-2 -29 10 -21 Q18 -24 28 -19 Q39 -20 45 -13 Q55 -12 56 -4 Q64 5 47 10 Q16 21 -31 14 Q-53 11 -55 0Z"
    fill="#bc7770"
    stroke="#985b53"
  />
  {#each crumbs as s (s.i)}
    {@const theta = 0.6 * Math.sin(turn) * Math.sin(Math.PI * blended)}
    <g
      transform="translate({49 *
        (s.x * Math.cos(theta) - s.y * Math.sin(theta))} {-3 +
        16 * (s.x * Math.sin(theta) + s.y * Math.cos(theta))}) rotate({s.angle +
        turn * 4}) scale({1 - 0.23 * blended})"
    >
      {@render mince(0)}
      {#if blended > 0}<g opacity={blended}
          ><path
            d="m-3 -2 4 -1 1 2 -3 1Z"
            fill={s.i % 3 ? "#ead0a5" : "#68784a"}
            stroke="none"
          /></g
        >{/if}
    </g>
  {/each}
{/snippet}

{#snippet meatball(formed: number, cooked = 0)}
  <g transform="scale({1.22 - 0.22 * formed} {0.66 + 0.34 * formed})">
    <path
      d={surface}
      fill={`hsl(${6 + 15 * cooked} ${40 + 3 * cooked}% ${64 - 24 * cooked}%)`}
      stroke={cooked > 0.6 ? "#79442f" : "#9d5a50"}
      stroke-width="1.6"
    />
    <path
      d="M-14 3 Q-7 12 3 10 Q12 8 15 0 Q16 10 6 13 Q-9 16 -14 6Z"
      fill={`hsl(${6 + 17 * cooked} 36% ${55 - 24 * cooked}%)`}
      stroke="none"
    />
    <path
      d="M-10 -5 q2 -4 5 -4 m5 0 q3 -3 6 -1 m-8 9 q2 -2 5 -1 m8 0 2 -3"
      fill="none"
      stroke={`hsl(${11 + 17 * cooked} 50% ${81 - 23 * cooked}%)`}
      stroke-width="1.8"
    />
    <path
      d="m-8 2 2 1 m8 -15 1 1 m5 16 2 -1"
      stroke="#737449"
      stroke-width="1.5"
    />
  </g>
{/snippet}

{#snippet cheese(melt = 0)}
  <g transform="scale({1 + 0.17 * melt} {1 + 0.21 * melt})">
    <path
      d="M-18 0 Q-18 -7 -9 -9 Q2 -13 13 -8 Q21 -4 19 3 Q17 9 6 11 Q-7 13 -15 8 Q-19 5 -18 0Z"
      fill={melt > 0.55 ? "#dfb778" : "#dedcca"}
      stroke="#b2a884"
      stroke-width="1.2"
    />
    <path
      d="M-18 -2 Q-18 -8 -9 -10 Q3 -14 13 -9 Q21 -5 18 1 Q16 7 5 8 Q-8 11 -16 5 Q-19 2 -18 -2Z"
      fill={`hsl(47 75% ${94 - 11 * melt}%)`}
      stroke="#cec9ac"
      stroke-width="1"
    />
    <path
      d="M-12 -4 q6 -5 11 -4 m8 9 5 -2"
      fill="none"
      stroke="#fffdf1"
      stroke-width="2"
    />
    {#if melt > 0}<path
        d="m-8 -3 q4 -4 8 -2 q-3 3 -8 2Z m13 5 q3 -3 6 -2 q-2 3 -6 2Z m2 -7 2 -1 1 1 -2 1Z"
        fill="#c2884d"
        stroke="none"
        opacity={melt}
      />{/if}
  </g>
{/snippet}

<!-- The liquid reaches the left meatball first, spreading between portions and glazing their tops. -->
{#snippet casserole(id: string, level: number, topped = 0, cooked = 0)}
  {@const poolX = mix(85, 160, level)}
  {@render dish()}
  <defs>
    <clipPath id="{id}-pool"
      ><ellipse cx="160" cy="123" rx="115" ry="29.5" /></clipPath
    >
    <clipPath id="{id}-spread"
      ><ellipse
        cx={poolX}
        cy="128"
        rx={130 * Math.sqrt(level)}
        ry={50 * Math.sqrt(level)}
      /></clipPath
    >
  </defs>
  {#if level > 0}<g clip-path="url(#{id}-pool)"
      ><g clip-path="url(#{id}-spread)">
        <ellipse
          cx="160"
          cy="123"
          rx="115"
          ry="29.5"
          fill={sauceColor}
          stroke="#aa4936"
        />
        <path
          d="M50 129 q11 6 28 7 m28 8 q16 4 25 3 m72 -5 q15 -1 28 -7 m13 -16 11 4"
          fill="none"
          stroke="#f4936b"
          stroke-width="2.2"
        />
        {#each spice as s (s.i)}<g
            transform="translate({159 + 102 * s.x} {124 + 24 * s.y}) scale(.67)"
            >{@render seasoningBit(2)}</g
          >{/each}
      </g></g
    >{/if}
  {#each portions as pos, i (pos)}
    <g transform="translate({pos[0]} {pos[1]}) rotate({((i % 3) - 1) * 9})"
      >{@render meatball(1, cooked)}</g
    >
    {#if level > 0}<g clip-path="url(#{id}-spread)"
        ><g
          transform="translate({pos[0]} {pos[1]}) rotate({((i % 3) - 1) * 9})"
        >
          <path
            d="M-15 -4 Q-14 -12 -6 -15 Q0 -19 7 -15 Q14 -15 16 -5 Q15 1 11 0 Q9 -1 7 3 Q4 7 2 4 L1 1 Q-4 -2 -7 1 Q-12 5 -15 -4Z"
            fill={sauceColor}
            stroke="#b5563e"
            stroke-width="1.1"
          />
          <path
            d="M-10 -8 q4 -5 10 -5"
            fill="none"
            stroke="#f59d70"
            stroke-width="2"
          />
        </g></g
      >{/if}
    {#if i < topped}<g
        transform="translate({pos[0] + 2} {pos[1] - 8}) rotate({((i % 3) - 1) *
          9})">{@render cheese(cooked)}</g
      >{/if}
  {/each}
{/snippet}

{#snippet scatter(
  t: number,
  kind: number,
  x: number,
  y: number,
  width: number,
  measured = false,
  stir = 0,
)}
  {@const away = ease(t, 0.76, 0.98)}
  {#if away < 1}
    <g opacity={1 - away}>
      {#if kind === 0 || (kind === 1 && !measured)}
        <g transform="translate(0 {y - 117 - 25 * away})"
          >{@render shaker(x, kind === 1, t)}</g
        >
      {:else}
        <g
          transform="translate({x} {y - 54 - 28 * away}) rotate({37 *
            ease(t, 0.04, 0.45)}) scale(.77)"
          >{@render spoon()}
          <path
            d="M-12 0 Q-10 -6 0 -7 Q9 -8 12 -4 Q5 1 -8 3Z"
            transform={measured && kind === 1 ? "scale(.72 .58)" : undefined}
            fill={kind === 1 ? "#574539" : "#78884e"}
            stroke="none"
            opacity={1 - ease(t, 0.14, 0.63)}
          />
        </g>
      {/if}
    </g>
  {/if}
  {#each spice as s (s.i)}
    {@const f = part(t, 0.13 + 0.019 * s.i, 0.42 + 0.019 * s.i)}
    {#if f > 0}
      {@const turn = kind * 2.1 + 2 * Math.PI * stir}
      {@const spread = ease(stir, 0.1, 0.9)}
      {@const px = mix(
        x + mix(4 * s.x, width * s.x, f),
        146 + 80 * (s.x * Math.cos(turn) - s.y * Math.sin(turn)),
        spread,
      )}
      {@const py = mix(
        y - 54 + 54 * f * f + 7 * s.y * f,
        120 + 22 * (s.x * Math.sin(turn) + s.y * Math.cos(turn)),
        spread,
      )}
      <g
        transform="translate({px} {py}) rotate({s.angle + stir * 90})"
        opacity={kind === 0 ? 1 - spread : 1}>{@render seasoningBit(kind)}</g
      >
    {/if}
  {/each}
{/snippet}
