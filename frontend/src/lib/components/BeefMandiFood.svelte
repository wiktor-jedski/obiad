<svelte:options namespace="svg" />

<script module lang="ts">
  import { cube } from "./BeefStewFood.svelte";
  import { grains, longGrain } from "./CurryRiceWithChickenFood.svelte";
  import { pot, lid } from "./OssobucoFood.svelte";
  import { strip, sites } from "./MejadraKitchen.svelte";
  import { cutPiece } from "./SpaghettiAllaPuttanescaFood.svelte";
  import { mix } from "./ZucchiniKitchen.svelte";
  export { beef, bits, onion, stock, bed, rice, cover, cookedMeat, spice };
  export const brothColor = "#b78546";
  // Ten large cuts in back-to-front order, around a clear spot for the foil cup.
  export const meats = [
    [112, 84],
    [139, 80],
    [168, 79],
    [197, 82],
    [220, 90],
    [92, 93],
    [117, 102],
    [146, 107],
    [179, 106],
    [206, 100],
  ];
  export const onions = sites(27),
    vegetables = sites(43),
    spices = sites(35);
  export const colors = [
    "#d0a958",
    "#9c733b",
    "#483e32",
    "#ad653a",
    "#98944f",
    "#75483b",
    "#748450",
  ];
</script>

{#snippet beef(i: number, coat: number, cooked: number, depth = 0, salt = 1)}
  <svg x="-18" y="-15" width="36" height={33 - depth * 21} overflow="hidden">
    <g transform="translate(18 15)">
      {@render cube(cooked)}
      <path
        d="M-14 -4 L-3 -10 Q0 -12 3 -10 L14 -7 L14 9 L4 15 L-1 16 L-13 12Z"
        fill="#ce9838"
        opacity={0.19 * coat * (1 - 0.5 * cooked)}
        stroke="none"
      />
      <g fill="none" stroke-linecap="round" stroke-width="1.65" opacity={coat}>
        <path
          d="M-10 -4 l2 -1 m4 -3 2 0 m2 6 3 -2 m4 -2 2 -1 M-8 4 l4 1 m8 5 4 -2"
          stroke={cooked > 0.55 ? "#b88551" : "#e0ad44"}
        />
        <path d="M-3 -5 l1 -.6 m6 8 1.5 -1 m-14 3 2 -.4" stroke="#80613c" />
      </g>
      {#if salt > 0 && cooked < 1}<path
          d="m-6 -4 1.1 -.7 m11 -1 1 0 m-7 12 .8 -.6"
          stroke="#fff0c8"
          stroke-width="1.2"
          opacity={salt * (1 - cooked)}
        />{/if}
      {#if cooked > 0}<path
          d={i % 2
            ? "M-10 2 q3 3 7 3 m9 2 5 -4 m-9 9 2 -1"
            : "M-9 -5 q3 -3 6 -2 M-9 4 l5 2 3 -.5 m6 3 4 -3"}
          fill="none"
          stroke="#cd9c72"
          stroke-width="1.5"
          opacity={cooked}
        />{/if}
    </g>
  </svg>
{/snippet}

{#snippet onion(i: number, gold: number)}<g
    transform="scale(.72 {0.7 - 0.14 * gold})"
    >{@render strip(i, gold * 0.59)}</g
  >{/snippet}
{#snippet bits(i: number, soft = 0)}
  <g transform="scale({1 + 0.13 * soft} {1 - 0.23 * soft})">
    {#if i % 3 === 0}<g transform="scale(1.13)"
        >{@render cutPiece("garlic", i)}</g
      >
    {:else if i % 3 === 1}<path
        d="M-4 -1.6 Q-2 -4 1 -3 L4 -1 L2 2 0 1 Q-1 -1 -3 1Z"
        fill="#638343"
        stroke="#4b6538"
        stroke-width="1"
      /><ellipse
        cx=".8"
        cy="-.7"
        rx="1"
        ry=".55"
        fill="#f2d89a"
        stroke="none"
      />
    {:else}<path
        d="M-5 0 l2 -3.8 5 -.8 3 3.2 -1.6 4 -5 1Z"
        fill={soft > 0.5 ? "#b45736" : "#d86144"}
        stroke="#9b4b37"
        stroke-width="1.1"
      /><path
        d="m-2 -1 2 -.9 m.5 2.4 1.5 -1"
        stroke="#efad68"
        stroke-width="1"
      />{/if}
  </g>
{/snippet}
{#snippet spice(i: number)}
  <path
    d={i % 7 === 6
      ? "M-2.7 .6 l2.2 -2.3 2.9 -.3 -1.7 2.2Z"
      : i % 7 === 1
        ? "M-2.6 .1 q2 -2.2 4.7 -1 q-1.6 2.4 -4.7 1Z"
        : "M-1.9 -.9 l2.5 -.8 1.4 2.1 -2.7 .8Z"}
    fill={colors[i % 7]}
    stroke="none"
  />
{/snippet}
{#snippet stock(level: number, color = brothColor)}
  {#if level > 0}
    <ellipse
      cx="160"
      cy={97 - 4 * level}
      rx={93 * Math.sqrt(level)}
      ry={22.5 * Math.sqrt(level)}
      fill={color}
      stroke="none"
    />
    <path
      d="M-75 1 q6 -5 17 -6 m76 19 q18 .5 33 -4 m-41 -22 q9 -.4 15 1.5"
      transform="translate(160 {97 - 4 * level}) scale({Math.sqrt(level)})"
      fill="none"
      stroke="#e9c183"
      stroke-width="1.3"
    />
  {/if}
{/snippet}
{#snippet bed(t: number, stir = 0)}
  {@const a = stir * 0.62}
  {#each onions as s (s.i)}<g
      transform="translate({160 +
        80 * (s.x * Math.cos(a) - s.y * Math.sin(a))} {94 +
        14 * (s.y * Math.cos(a) + s.x * Math.sin(a))}) rotate({s.angle +
        19 * stir})">{@render onion(s.i, 1)}</g
    >{/each}
  {#if t >= 1}{#each vegetables as s (s.i)}<g
        transform="translate({160 +
          83 * (s.x * Math.cos(a + 0.63) - s.y * Math.sin(a + 0.63))} {93 +
          17 *
            (s.y * Math.cos(a + 0.63) +
              s.x * Math.sin(a + 0.63))}) rotate({s.angle + 30 * stir})"
        >{@render bits(s.i, 1)}</g
      >{/each}{/if}
  {#if t >= 2}{#each spices as s (s.i)}<g
        transform="translate({160 + 78 * s.x} {94 +
          15 * s.y}) rotate({s.angle})">{@render spice(s.i)}</g
      >{/each}{/if}
{/snippet}
{#snippet rice(cook: number, fluff = 0, swirl = 0)}
  {#if cook > 0}
    <path
      d="M-91 1 Q-93 -6 -77 -11 Q-66 -17 -58 -16 Q-43 -23 -33 -20 Q-18 -26 -4 -23 Q13 -27 24 -22 Q37 -24 48 -18 Q68 -19 78 -10 Q91 -10 92 -1 Q95 8 76 12 Q62 19 44 17 Q28 23 14 20 Q0 25 -17 21 Q-34 25 -51 17 Q-70 18 -79 10 Q-89 10 -91 1Z"
      transform="translate(160 {93 - 1.6 * cook}) scale({0.73 +
        0.27 * cook} {0.66 + 0.34 * cook})"
      fill="#e6c47b"
      stroke="#c2a15c"
      stroke-width="1.1"
      opacity={cook}
    />
  {/if}
  {#each grains as s (s.i)}
    {@const a = swirl * (0.68 + 0.12 * (s.i % 3))}
    {@const x =
      160 + (76 + 10 * cook) * (s.x * Math.cos(a) - s.y * Math.sin(a))}
    {@const y =
      93 +
      (15 + 3 * cook) * (s.y * Math.cos(a) + s.x * Math.sin(a)) -
      cook * (1 + 3 * (1 - s.x * s.x - s.y * s.y))}
    <g
      transform="translate({x} {y -
        fluff * (1.9 + (s.i % 4))}) rotate({s.angle +
        11 * swirl +
        fluff * ((s.i % 4) - 1.5) * 12}) scale({0.83 + 0.24 * cook})"
      opacity={0.69 + 0.31 * cook}
      >{@render longGrain(s.i, cook, 0.23 + 0.24 * cook)}</g
    >
  {/each}
{/snippet}
{#snippet cover(closed: number, side = 1)}
  <g
    opacity={Math.min(1, closed * 5)}
    transform="translate({160 + side * 87 * (1 - closed)} {93 -
      64 * (1 - closed)}) rotate({side * 14 * (1 - closed)}) scale(1 {mix(
      0.6,
      1.08,
      closed,
    )})">{@render lid()}</g
  >
{/snippet}
{#snippet cookedMeat()}
  {#each meats as m, i (m)}<g
      transform="translate({m[0]} {m[1] - 3}) rotate({((i % 3) - 1) *
        7}) scale(.85 .68)">{@render beef(i, 1, 1)}</g
    >{/each}
{/snippet}
