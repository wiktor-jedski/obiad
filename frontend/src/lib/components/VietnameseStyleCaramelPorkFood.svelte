<svelte:options namespace="svg" />

<script module lang="ts">
  import WoodenSpoon from "./WoodenSpoon.svelte";
  import { shoulder } from "./PorkCassouletFood.svelte";
  import { shred } from "./SweetAndSourChickenFood.svelte";
  import { sites } from "./MejadraKitchen.svelte";
  import { ease, mix } from "./ZucchiniKitchen.svelte";
  export {
    pork,
    aromatic,
    sauce,
    aromatics,
    seasonedPork,
    stirrer,
    onionShred,
  };
  export const porkSites = [
    [-46, -9],
    [-21, -12],
    [5, -12],
    [31, -9],
    [55, -4],
    [-64, 0],
    [-38, 3],
    [-10, 1],
    [19, 2],
    [47, 7],
    [-22, 12],
    [11, 12],
  ].map(([x, y], i) => ({
    x,
    y,
    i,
    angle: ((i * 17) % 35) - 17,
    size: i === 11 ? 0.92 : 0.67 + 0.045 * (i % 3),
  }));
  export const spices = sites(44);
  export const garnish = sites(20);
  const bubbles = sites(24);
  export const plateX = 82,
    plateY = 55,
    rim = 48;
  export const plateDX = (x: number) => x * 0.55;
  export const plateDY = (y: number) => y * 0.66;
  export function orbitX(x: number, y: number, a: number) {
    return x * Math.cos(a) - y * 4.4 * Math.sin(a);
  }
  export function orbitY(x: number, y: number, a: number) {
    return y * Math.cos(a) + (x * Math.sin(a)) / 4.4;
  }
  export const turn = (t: number, n = 2) =>
    n * 2 * Math.PI * ease(t, 0.105, 0.87);
</script>

{#snippet pork(i: number, brown: number, glaze = 0)}
  {@render shoulder(brown)}
  <g stroke="none">
    <path
      d="M-11 -5l5 -2 2 1 -4 2z M2 -9l4 1 -2 1.5 -4 -.4z M4 2l6 -2 -1 2 -5 1.6z"
      fill="#78402b"
      opacity={brown * 0.64}
    />
    {#if glaze > 0}<g opacity={glaze}>
        <path
          d="M-13.6 -6l13.6 -6.5 15.5 5.7 -3.1 12.7 -14.4 4.7 -12.1 -6.2Z"
          fill="#74331c"
          opacity=".77"
        />
        <path
          d="M-12 -6l12 -5.7 13 4.9 -13.1 4.7Z"
          fill={i % 3 ? "#ac572c" : "#ba6534"}
        />
        <path
          d="M-9.1 -6.1l6.5 -2.7m5.4 1 4.1 1.3M3.3 2.9l5 -1.6"
          stroke="#f3bb76"
          stroke-width="1.55"
          fill="none"
        />
      </g>{/if}
  </g>
{/snippet}

{#snippet aromatic(i: number, soft: number)}
  {#if i % 5 < 3}
    <g transform="scale(1 {1 - 0.23 * soft})" stroke-width=".8">
      <path
        d="M-4 -.9l2.7 -2.8 4.5 .4 1.4 2.1 -1.8 3.2 -5 -.4Z"
        fill={`hsl(${mix(-17, 37, soft)} 46% ${mix(84, 74, soft)}%)`}
        stroke={soft > 0.5 ? "#b69067" : "#b38494"}
      />
      <path d="m-1.6 -1.7 2.6 .1" fill="none" stroke="#fcdec4" />
    </g>
  {:else if i % 5 === 3}<g transform="scale(.86)">{@render shred()}</g>
  {:else}<path
      d="M-3.6 -1.6l3 -1.3 4.2 1.1 -1.3 2.7 -4.5 .8Z"
      fill={soft > 0.5 ? "#bf5431" : "#dd5840"}
      stroke="#96422f"
      stroke-width=".85"
    />{/if}
{/snippet}

{#snippet aromatics(soft: number, a = 0)}
  {#each spices as s (s.i)}<g
      transform="translate({orbitX(71 * s.x, 15 * s.y, a)} {orbitY(
        71 * s.x,
        15 * s.y,
        a,
      )}) rotate({s.angle + 15 * Math.sin(a)})">{@render aromatic(s.i, soft)}</g
    >{/each}
{/snippet}

{#snippet sauce(
  amount: number,
  glaze: number,
  boil: number,
  t: number,
  red = 0,
)}
  {#if amount > 0}
    {@const radius = Math.sqrt(amount)}
    <g
      transform="translate({-16 * (1 - radius)} 0) scale({radius *
        (1 - 0.14 * glaze)} {radius * (1 - 0.31 * glaze)})"
    >
      <path
        d="M-82 1C-84 -9 -47 -17 -16 -18Q22 -21 54 -13Q83 -9 83 -.8C83 9 44 17 10 18Q-43 21 -73 9Q-82 6 -82 1Z"
        fill={`hsl(${mix(33, 22, glaze) - 3 * red} ${mix(50, 66, glaze)}% ${mix(46, 27, glaze)}%)`}
        stroke={glaze > 0.5 ? "#73391e" : "#96632e"}
        stroke-width="1.1"
      />
      <path
        d="M-68 1q8 6 26 7m4 -19q23 -6 45 -4m39 24q9 -1 17 -6"
        stroke={glaze > 0.5 ? "#ca894d" : "#edc78d"}
        fill="none"
        stroke-width="1.7"
      />
      {#if boil > 0}{#each bubbles as b (b.i)}
          {@const f = (t * 6 + 0.288 * b.i) % 1}
          <ellipse
            cx={74 * b.x}
            cy={15 * b.y - 2 * f}
            rx={1 + 3.1 * f}
            ry={0.8 + 1.6 * f}
            fill="#deaa6e"
            stroke="#ffe2a8"
            stroke-width=".9"
            opacity={boil * (1 - f)}
          />
        {/each}{/if}
    </g>
  {/if}
{/snippet}

{#snippet seasonedPork(glaze: number, a = 0, ripple = 0)}
  {#each porkSites as s (s.i)}
    <g
      transform="translate({orbitX(s.x, s.y, a)} {orbitY(s.x, s.y, a) +
        ripple * Math.sin(1.7 * s.i + a)}) rotate({s.angle +
        10 * Math.sin(a)}) scale({s.size})">{@render pork(s.i, 1, glaze)}</g
    >
  {/each}
{/snippet}

{#snippet stirrer(t: number, cx: number, cy: number, reach = 54, n = 2)}
  {@const contact = ease(t, 0, 0.105) - ease(t, 0.87, 1)}
  {@const a = turn(t, n)}
  {#if contact > 0}<g opacity={contact}
      ><WoodenSpoon
        x={cx + reach * Math.cos(a)}
        y={cy + 12 * Math.sin(a) - 31 * (1 - contact)}
        angle={32 - 19 * Math.sin(a)}
      /></g
    >{/if}
{/snippet}

{#snippet onionShred(i: number)}
  <path
    transform="scale(1.15 1.4)"
    d={i % 3
      ? "M-12 1Q-5 -3 1 -1.2Q7 1 13 -2.2Q7 2 1 .8Q-4 -.8 -12 2.3Z"
      : "M-12 -1.6Q-3 -3 3 .1Q8 2.5 12 .2Q10 3.8 3 2.2Q-4 -.8 -12 -.4Z"}
    fill={["#87b76b", "#e1edba", "#95c37b", "#b8d88e"][i % 4]}
    stroke={i % 4 === 1 ? "#91a963" : "#507f43"}
    stroke-width=".65"
  />
{/snippet}
