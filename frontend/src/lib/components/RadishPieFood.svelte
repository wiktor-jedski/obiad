<svelte:options namespace="svg" />

<script module lang="ts">
  import { bowl, ease, mix, part } from "./ZucchiniKitchen.svelte";
  import { fork } from "./CarbonaraFood.svelte";
  import { sites } from "./MejadraKitchen.svelte";
  import { tray } from "./FalafelPitaFood.svelte";
  import { crumb } from "./FavaFood.svelte";
  import { garnish } from "./PotatoSaladFood.svelte";

  export {
    bulb,
    tops,
    roastDish,
    cube,
    onionBit,
    butter,
    tin,
    pastry,
    filling,
    topping,
    pie,
  };
  export type Topping = "cheese" | "nuts" | "parsley";
  export const veg = sites(46).map((s) => ({ ...s, radish: s.i % 5 < 3 }));
  export const scatter = {
    cheese: sites(18).sort((a, b) => a.x - b.x),
    // Rotate the walnut distribution so each piece doesn't cover a cheese crumble.
    nuts: sites(16)
      .map((s) => ({
        ...s,
        x: 0.8 * s.x - 0.6 * s.y,
        y: 0.6 * s.x + 0.8 * s.y,
      }))
      .sort((a, b) => a.x - b.x),
    parsley: sites(31).sort((a, b) => a.x - b.x),
  };
  const brownedSpots = veg.filter((s) => s.i % 3 === 0);
  const roots = [
    [-53, -10, -16],
    [-16, -12, 9],
    [22, -11, 28],
    [55, -7, -13],
    [-38, 6, -23],
    [0, 6, 8],
    [39, 7, 18],
  ];
  const sectors = [0, 1, 2, 3, 4];
  export const release = (i: number, n: number) => 0.08 + (0.69 * i) / (n - 1);
</script>

{#snippet bulb(roast = 0, oil = 0)}
  <path
    d="M-2 12 C-2 18 2 19 0 24 Q4 21 3 17 L3 11Z"
    fill="#ecd7ba"
    stroke="#af8a78"
    stroke-width="1.05"
  />
  <path
    d="M-4 -14 Q-11 -15 -15 -8 C-22 4 -12 12 -5 15 Q0 18 5 14 C14 10 20 1 16 -8 Q13 -16 5 -14 Q0 -12 -4 -14Z"
    fill={`hsl(${349 + 15 * roast} ${69 - 31 * roast}% ${52 - 2 * roast}%)`}
    stroke="#883f44"
    stroke-width="1.65"
  />
  <path
    d="M-11 -7 q2 -5 7 -5 M8 8 l2 -2"
    fill="none"
    stroke="#f69695"
    stroke-width="2.2"
  />
  <path
    d="M-1 14 Q0 9 6 8 Q11 5 15 -2 Q14 9 4 14 Q1 17 -1 14Z"
    fill="#f1bdac"
    stroke="none"
  />
  <g opacity={roast} stroke="#945845" fill="none" stroke-width="1.6"
    ><path
      d="M-13 0 q-2 4 2 6 m3 -16 q3 -3 8 -2 m7 6 q3 -2 4 -1 M3 9 l3 -2"
    /><path d="M-6 10 q4 2 7 0" /></g
  >
  <path
    d="M-9 -5 q2 -4 5 -4 m5 0 2 1"
    stroke="#fff0ad"
    fill="none"
    stroke-width="2.1"
    opacity={oil * 0.88}
  />
{/snippet}

{#snippet tops()}
  <g transform="translate(0 -14)">
    {#each [-38, -7, 26] as a (a)}
      <g transform="rotate({a}) scale({a === -7 ? 1 : 0.8})">
        <path
          d="M0 1 Q2 -6 0 -15"
          stroke="#659354"
          fill="none"
          stroke-width="2.5"
        />
        <path
          d="M0 -9 Q-7 -10 -6 -16 Q-11 -17 -7 -23 Q-10 -29 -4 -30 Q-2 -37 2 -39 Q8 -37 7 -30 Q13 -27 8 -22 Q12 -17 6 -15 Q5 -10 0 -9Z"
          fill={a < 0 ? "#64a051" : "#81ac59"}
          stroke="#4b7744"
          stroke-width="1.2"
        />
        <path
          d="M0 -10 L2 -33 m-1 14 -4 -4 m4 -1 4 -4"
          stroke="#b2ca85"
          stroke-width="1.2"
          fill="none"
        />
      </g>
    {/each}
  </g>
{/snippet}

{#snippet roastDish(roast: number, oil = 1)}
  <path
    d="M-89 -2 L-86 21 Q0 34 85 21 L90 -2Z"
    fill="#728c92"
    stroke="#46585b"
  />
  <g transform="scale(.75 .61) translate(-158 -113)">{@render tray()}</g>
  {#each roots as [x, y, a] (x)}
    <g
      transform="translate({x} {y - 5}) rotate({a}) scale({0.78 -
        0.07 * roast})"
      >{@render bulb(roast, ease(oil, (x + 54) / 126, (x + 69) / 126))}</g
    >
  {/each}
  <path
    d="M-81 17 Q0 22 80 17"
    fill="none"
    stroke="#b8c6c2"
    stroke-width="1.7"
  />
{/snippet}

{#snippet cube(i = 0)}
  <g stroke="#ad7a71" stroke-width="1.05">
    <path d="M-5 -2 L0 -5.2 L5.3 -2.8 L.7 .6Z" fill="#f1cbb7" />
    <path
      d="M-5 -2 L.7 .6 L.6 5.2 L-5 2.6Z"
      fill={i % 3 === 0 ? "#cf9b89" : "#d99f91"}
    />
    <path
      d="M.7 .6 L5.3 -2.8 L5.3 2 L.6 5.2Z"
      fill={i % 3 === 1 ? "#ddac9d" : "#bb746f"}
    />
    {#if i % 3 !== 1}<path
        d="M-4.9 -2.2 L-.1 -5 L1.8 -4.4 L-3.9 -1.2Z"
        fill="#b76568"
        stroke="none"
      />{/if}
  </g>
{/snippet}
{#snippet onionBit(cooked = 0)}
  <path
    d="M-4.7 -1.7 L-.7 -4.1 L4.6 -2.6 L4 1.8 L-.5 3.8 L-4.2 2.4Z"
    fill={`hsl(${323 + 42 * cooked} ${37 - 9 * cooked}% ${82 - 8 * cooked}%)`}
    stroke={cooked > 0.55 ? "#a8787b" : "#98617c"}
    stroke-width="1.05"
  />
  <path
    d="M-3.2 -1.3 l3.6 1.2 3.2 -1.7"
    fill="none"
    stroke="#fff1df"
    stroke-width="1.1"
  />
{/snippet}
{#snippet butter()}
  <g stroke="#b9934e" stroke-width="1.35"
    ><path d="M-16 -4 L-3 -10 L16 -5 L15 4 L1 10 L-16 5Z" fill="#edc76e" /><path
      d="M-16 -4 L-3 -10 L16 -5 L2 2Z"
      fill="#ffecaa"
    /><path d="M2 2 l-1 8" fill="none" /></g
  >
{/snippet}

{#snippet tin()}
  <path
    d="M-99 -1 Q-93 25 -79 33 Q-3 62 77 34 Q91 30 99 -1Z"
    fill="#7597a2"
    stroke="#496973"
  />
  <path
    d="M-78 27 Q-48 40 -15 41"
    fill="none"
    stroke="#c2dad8"
    stroke-width="2.7"
  />
  <ellipse rx="100" ry="37" fill="#d4dfd9" stroke="#52727a" />
  <ellipse
    rx="94.5"
    ry="32"
    fill="#a4bcbf"
    stroke="#809da0"
    stroke-width="1.45"
  />
{/snippet}

<!-- Five overlapping fan-shaped sheets settle in the well. Only their overhanging corners fold back. -->
{#snippet pastry(lined: number, baked = 0)}
  {#each sectors as i (i)}
    {@const drop = ease(lined, 0.015 + i * 0.115, 0.205 + i * 0.115)}
    {@const tuck = ease(lined, 0.65 + i * 0.036, 0.82 + i * 0.036)}
    {@const edge = 109 - 15 * tuck}
    {#if drop > 0}
      <g
        transform="translate({(i % 2 ? 34 : -39) * (1 - drop)} {-90 *
          (1 - drop)}) scale(1 .378) rotate({i * 72 - 91 + 12 * (1 - drop)})"
        opacity={Math.min(1, drop * 7)}
      >
        <path
          d="M-10 -8 L65 -66 L{edge - 20} {-62 - 9 * (1 - tuck)} L{edge -
            14} -48 L{edge - 10} -50 L{edge - 10} -34 L{edge - 2} -29 L{edge -
            5} -18 L{edge + 2} -9 L{edge - 2} 7 L{edge + 1} 20 L{edge -
            10} 27 L{edge - 7} 39 L{edge - 16} 43 L{edge - 18} {63 +
            6 * (1 - tuck)} L62 61 L-10 11Z"
          fill={`hsl(${44 - 9 * baked} ${58 + 12 * baked}% ${85 - (i % 2) * 4 - 24 * baked}%)`}
          stroke={`hsl(35 43% ${65 - 24 * baked}%)`}
          stroke-width="1.4"
          vector-effect="non-scaling-stroke"
        />
        <path
          d="M78 -50 l3 11 -3 10 8 13 -4 12 m7 15 -6 7 3 9 -8 12 M32 -19 Q64 -29 74 -37 M53 25 l14 4 7 9"
          stroke={`hsl(40 55% ${72 - 17 * baked}%)`}
          stroke-width="1.1"
          vector-effect="non-scaling-stroke"
          fill="none"
        />
      </g>
    {/if}
  {/each}
{/snippet}

{#snippet topping(kind: Topping, i: number, bake = 0)}
  {#if kind === "cheese"}<g transform="scale(1.05)">{@render crumb(i)}</g>
  {:else if kind === "nuts"}
    <path
      d="M-6 -.5 Q-8 -3 -5 -5 Q-3 -6 -2 -3 Q-1 -7 2 -5 Q4 -5 3 -2 Q7 -4 7 -1 Q8 2 4 3 Q4 6 1 5 L-1 3 Q-4 5 -5 3Z"
      fill={`hsl(${33 - 4 * bake} 56% ${64 - 14 * bake}%)`}
      stroke="#805736"
      stroke-width="1.35"
    />
    <path
      d="M-4 -2 l2 1 2 -2 1 3 3 -1 m-3 1 -1 2"
      stroke="#a5764c"
      stroke-width="1.1"
      fill="none"
    />
  {:else}<g transform="scale(.8)">{@render garnish(1)}</g>{/if}
{/snippet}

{#snippet scattered(kind: Topping, t: number, bake: number)}
  {#if t > 0 && t < 0.96}
    {@const enter = ease(t, 0, 0.07)}
    {@const leave = ease(t, 0.77, 0.96)}
    {@const sx = -78 + 156 * t}
    <g
      transform="translate({sx} {-62 - 18 * (1 - enter) - 30 * leave})"
      opacity={enter * (1 - leave)}
    >
      {#if kind === "cheese"}
        {@const remaining = 1 - part(t, 0.07, 0.78)}
        {#if remaining > 0}<g
            transform="scale({remaining} {Math.min(1, remaining * 4)})"
          >
            <path
              d="M1 0 l-3 -4 3 -3 -2 -5 5 -4 Q17 -22 31 -15 Q38 -10 32 -1 Q23 6 7 3Z"
              fill="#faf6e4"
              stroke="#bcae91"
              stroke-width="1.5"
            />
            <path
              d="M4 -13 l3 2 -2 4 3 2 -3 3 M16 -13 q6 -3 11 1"
              stroke="#d6cbb3"
              stroke-width="1.5"
              fill="none"
            />
          </g>{/if}
        <g
          transform="translate(2 {-4 -
            8 * (1 - Math.abs(Math.sin(t * 35)))}) scale(.65)"
          >{@render fork()}</g
        >
      {:else}
        <g transform="rotate({-30 * enter}) scale(.36 .33) translate(71 0)">
          {@render bowl()}
          {#each scatter[kind] as s, i (s.i)}
            {@const at = release(i, scatter[kind].length)}
            {@const slide = ease(t, at - 0.07, at)}
            {#if t < at}<g
                transform="translate({mix(47 * s.x, -71, slide)} {(9 * s.y -
                  1) *
                  (1 - slide)}) rotate({s.angle}) scale(1.6)"
                >{@render topping(kind, s.i)}</g
              >{/if}
          {/each}
        </g>
      {/if}
    </g>
  {/if}
  {#if t > 0}
    {#each scatter[kind] as s, i (s.i)}
      {@const at = release(i, scatter[kind].length)}
      {@const f = part(t, at, at + 0.18)}
      {#if t >= at}
        <g
          transform="translate({mix(-78 + 156 * at, 78 * s.x, f)} {mix(
            -62,
            24 * s.y - 2,
            f * f,
          )}) rotate({s.angle + 65 * (1 - f)})"
          >{@render topping(kind, s.i, bake)}</g
        >
      {/if}
    {/each}
  {/if}
{/snippet}

{#snippet filling(
  custard: number,
  cheese: number,
  bake: number,
  nuts: number,
  greens: number,
)}
  {#if custard > 0}<ellipse
      rx={84 * Math.sqrt(custard)}
      ry={28 * Math.sqrt(custard)}
      fill={`hsl(${46 - 9 * bake} 69% ${77 - 10 * bake}%)`}
      stroke="#c49f65"
      stroke-width="1.3"
    />{/if}
  {#each veg as s (s.i)}
    <g
      transform="translate({77 * s.x} {23 * s.y}) rotate({s.angle *
        0.44}) scale({1 - 0.23 * custard - (s.i % 3) * 0.07 * custard})"
      opacity={1 - 0.2 * custard}
    >
      {#if s.radish}{@render cube(s.i)}{:else}{@render onionBit(1)}{/if}
    </g>
  {/each}
  {#if bake > 0}<g fill="#a77739" opacity={bake * 0.58} stroke="none"
      >{#each brownedSpots as s (s.i)}<ellipse
          cx={74 * s.x - 1}
          cy={23 * s.y + 2}
          rx="3.3"
          ry="1.4"
        />{/each}</g
    >{/if}
  {@render scattered("cheese", cheese, bake)}
  {@render scattered("nuts", nuts, bake)}
  {@render scattered("parsley", greens, bake)}
{/snippet}
{#snippet pie(
  custard: number,
  cheese: number,
  bake: number,
  nuts: number,
  greens: number,
)}
  {@render tin()}{@render pastry(1, bake)}{@render filling(
    custard,
    cheese,
    bake,
    nuts,
    greens,
  )}
{/snippet}
