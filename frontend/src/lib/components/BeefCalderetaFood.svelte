<svelte:options namespace="svg" />

<script module lang="ts">
  import { cube, coin } from "./BeefStewFood.svelte";
  import { potatoRound } from "./PotatoCasseroleDish.svelte";
  import { onionDie, ease, part, mix } from "./ZucchiniKitchen.svelte";
  import { sites } from "./MejadraKitchen.svelte";
  import { oil } from "./BeefBourguignonFood.svelte";
  import { bowl } from "./KitchenWok.svelte";
  import { plate } from "./BreadOmeletteFood.svelte";
  export {
    slice,
    aromatic,
    alliums,
    oilPool,
    oilDose,
    feeder,
    beef,
    broth,
    stew,
    garnish,
  };
  export type Veg = "potato" | "carrot" | "green" | "red";
  export const oilColor = "#d7b34f",
    gravy = "#a14d2c";
  export const aromatics = sites(35);
  export const meats = [
    [-46, -3, 0.7],
    [-17, -7, 0.69],
    [20, -7, 0.71],
    [49, -2, 0.67],
    [-28, 6, 0.76],
    [11, 4, 0.93],
    [38, 8, 0.66],
  ];
  export const veggies: { k: Veg; x: number; y: number; a: number }[] = [
    { k: "green", x: 34, y: -9, a: 9 },
    { k: "red", x: -39, y: -8, a: -9 },
    { k: "green", x: -6, y: 1, a: 12 },
    { k: "red", x: 50, y: 4, a: -12 },
    { k: "potato", x: 0, y: -9, a: -7 },
    { k: "carrot", x: -57, y: 3, a: 8 },
    { k: "potato", x: -10, y: 11, a: 7 },
    { k: "carrot", x: 30, y: 0, a: -13 },
  ];
  const bubbles = sites(18);
  const specks = sites(27);
  const plateTilt = 28;
  // The plate pivots about its near lip; contents slide to the lip before their free fall.
  export function feed(
    t: number,
    i: number,
    n: number,
    u: number,
    v: number,
    x: number,
    y: number,
    lipX = 127,
    lipY = 49,
    side = 1,
  ) {
    const at = 0.1 + (0.24 * i) / n,
      slide = ease(t, at, at + 0.19),
      fall = part(t, at + 0.19, at + 0.55);
    const a = (side * plateTilt * ease(t, 0.035, 0.29) * Math.PI) / 180;
    const dx = mix(u * 34 - 42 * side, 0, slide),
      dy = mix(v * 7 - 1, 0, slide);
    return {
      x: mix(lipX + dx * Math.cos(a) - dy * Math.sin(a), x, fall),
      y: mix(lipY + dx * Math.sin(a) + dy * Math.cos(a), y, fall * fall),
      fall,
    };
  }
</script>

{#snippet slice(kind: Veg, gold = 0, i = 0)}
  {#if kind === "potato"}<g transform="scale(.7 .91)"
      >{@render potatoRound(gold, i)}</g
    >
  {:else if kind === "carrot"}
    {@render coin()}
    {#if gold > 0}<g opacity={gold}
        ><path
          d="M-9 -3q.7 -5 7 -6l2 1 -3 2 -4 1 -1 3Z M4 3q4 0 6 -3l-1 4 -5 2Z"
          fill="#ae5b29"
          stroke="none"
        /><path d="M-4 -5q2 -2 5 -1" stroke="#ffc679" /></g
      >{/if}
  {:else}
    {@const rim = kind === "red" ? "#ad4435" : "#4a7c40"}
    {@const light = kind === "red" ? "#f3865c" : "#a2bd67"}
    <path
      d="M-12 -2q0 -5 6 -5q4 -4 8 -1q6 -2 8 2q6 2 3 6q.4 5 -5 5q-5 4 -10 1q-6 2 -8 -2q-6 -.4 -2 -6Z M-8 -.6q-1 2.3 2.3 2.7q1.6 3.3 6.1 1.8q3.3 2 6.3 -.5q4 -.2 3.3 -3.2q2.2 -1.6 -1.9 -3.1q-1.6 -2.6 -5.3 -1.3q-3.1 -2.3 -6.1 .2q-3.9 -.4 -4.7 3.4Z"
      fill-rule="evenodd"
      fill={rim}
      stroke={rim}
      stroke-width="1.1"
    />
    <path
      d="M-11 -2q.4 -4 5.5 -4q3.2 -3.8 7.3 -1q5.7 -2.2 7.6 1.4q4.7 1.6 3.2 5"
      fill="none"
      stroke={light}
      stroke-width="2"
    />
  {/if}
{/snippet}

{#snippet aromatic(i: number, soft = 0)}
  {#if i % 3 !== 0}<g
      opacity={1 - 0.26 * soft}
      transform="scale(1 {1 - 0.3 * soft})">{@render onionDie()}</g
    >
  {:else}<path
      d="m-3 -.5 1.3 -2 3.6 -.4 1.5 2.1 -2 2.4 -3.3 -.3Z"
      fill={soft ? "#e7c796" : "#ffebc4"}
      stroke="#b09870"
      stroke-width=".9"
    />{/if}
{/snippet}
{#snippet alliums(soft: number, turn = 0)}
  {#each aromatics as s (s.i)}
    <g
      transform="translate({160 +
        64 * (s.x * Math.cos(turn) - s.y * Math.sin(turn))} {96 +
        12 * (s.y * Math.cos(turn) + s.x * Math.sin(turn))}) rotate({s.angle +
        12 * Math.sin(turn)}) scale(.79 .78)">{@render aromatic(s.i, soft)}</g
    >
  {/each}
{/snippet}
{#snippet oilPool(amount: number)}<g transform="translate(160 96) scale(.8 .77)"
    >{@render oil(amount)}</g
  >{/snippet}
{#snippet oilDose(t: number, reserved: boolean, x: number, y: number)}
  {@const lift = ease(t, 0.06, 0.27) - ease(t, 0.7, 0.94)}
  {@const tilt = 36 * (ease(t, 0.25, 0.4) - ease(t, 0.65, 0.76))}
  {@const head = part(t, 0.365, 0.435)}
  {@const tail = part(t, 0.62, 0.69)}
  {@const lx = mix(59, x, lift)}
  {@const ly = mix(151, 57, lift)}
  <g transform="translate({lx} {ly}) rotate({tilt}) scale(.8) translate(-28 0)"
    >{@render bowl(
      oilColor,
      (reserved ? 0.53 : 1) - (reserved ? 0.53 : 0.47) * ease(t, 0.36, 0.63),
    )}</g
  >
  {#if head > tail}<path
      d="M{lx} {mix(ly, y, tail)} Q{lx + 3} {mix(
        ly,
        y,
        (head + tail) / 2,
      )} {lx + 2} {mix(ly, y, head)}"
      stroke={oilColor}
      stroke-width="3.8"
      fill="none"
    />{/if}
{/snippet}
{#snippet feeder(t: number, lipX = 127, lipY = 49, side = 1)}
  {@const leave = ease(t, 0.87, 1)}
  {#if leave < 1}<g
      transform="translate({lipX - 22 * side * leave} {lipY -
        8 * leave}) rotate({side *
        plateTilt *
        ease(t, 0.035, 0.29) *
        (1 - leave)}) translate({-42 * side} 0) scale(.5 .64)"
      opacity={1 - leave}>{@render plate()}</g
    >{/if}
{/snippet}
{#snippet beef(brown: number, depth: number, turn = 0, omit = -1)}
  {#each meats as m, i (m)}
    {#if i !== omit}<g
        transform="translate({160 +
          m[0] +
          3 * Math.sin(turn) * Math.sin(i)} {96 +
          m[1] +
          1.8 * depth +
          Math.sin(turn) * Math.cos(i)}) rotate({(i % 3) * 5 -
          5}) scale({m[2]} {m[2] * (0.84 - 0.18 * depth)})"
        >{@render cube(brown, depth * 0.72)}</g
      >{/if}
  {/each}
{/snippet}
{#snippet garnish()}
  {#each veggies as v (v)}<g
      transform="translate({160 + v.x} {96 + v.y}) rotate({v.a}) scale(.73 .66)"
      >{@render slice(v.k, 1)}</g
    >{/each}
{/snippet}
{#snippet broth(level: number, rich: number, turn = 0)}
  {@render oilPool(1)}{@render alliums(1, turn)}
  {#if level > 0}
    <g
      transform="translate({mix(145, 160, level)} 96) scale({Math.sqrt(level)})"
    >
      <ellipse
        rx="73"
        ry="17"
        fill={`hsl(${12 + rich * 6} ${64 - rich * 8}% ${47 - rich * 8}%)`}
        stroke="none"
      />
      {#each specks as s (s.i)}<path
          d="M-1.5 .4 l1.7 -1.2 1.3 .8 -1.4 .9Z"
          fill={s.i % 3 ? "#da824e" : "#d7b27c"}
          stroke="none"
          transform="translate({67 * s.x + 1.6 * Math.sin(turn + s.i)} {13 *
            s.y}) rotate({s.angle})"
        />{/each}
      <path
        d="M-66 -2q5 -4 13 -4 M32 12q11 -.3 18 -3 M8 -13l12 1"
        stroke="#e29b62"
        stroke-width="1.35"
        fill="none"
      />
    </g>
  {/if}
{/snippet}
{#snippet stew(
  level: number,
  rich: number,
  boil: number,
  t: number,
  veg = false,
  turn = 0,
  omit = -1,
)}
  {@render broth(level, rich, turn)}
  {@render beef(1, level, turn, omit)}
  {#if veg}{@render garnish()}{/if}
  {#if boil > 0}{#each bubbles as s (s.i)}
      {@const f = (t * 4 + 0.331 * s.i) % 1}
      <ellipse
        cx={160 + 68 * s.x}
        cy={96 + 13 * s.y - f}
        rx={0.9 + 3.4 * f}
        ry={0.65 + 1.6 * f}
        fill="none"
        stroke="#ffcc8f"
        stroke-width="1.25"
        opacity={boil * (1 - f)}
      />
    {/each}{/if}
{/snippet}
