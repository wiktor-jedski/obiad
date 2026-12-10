<svelte:options namespace="svg" />

<script module lang="ts">
  import { sites } from "./MejadraKitchen.svelte";
  import { ease, mix, onionDie } from "./ZucchiniKitchen.svelte";
  import { cube } from "./ChickenCouscousFood.svelte";
  import { pea } from "./ChickenGratinFood.svelte";
  import { ring } from "./PotatoSaladFood.svelte";
  import { bite } from "./SamlarKariKhmerRedCurryFood.svelte";
  import { bowl } from "./KitchenWok.svelte";
  import { spatula } from "./SlottedSpatula.svelte";
  export { piece, riceBase, stirrer, drizzle, crumbs };
  export type Kind =
    | "chicken"
    | "egg"
    | "onion"
    | "carrot"
    | "pea"
    | "aromatic"
    | "white"
    | "green"
    | "rice";
  function scatter(kind: Kind, n: number, phase: number, size: number) {
    const c = Math.cos(phase),
      s = Math.sin(phase);
    return sites(n).map((v) => ({
      kind,
      i: v.i,
      x: 76 * (v.x * c - v.y * s),
      y: 16 * (v.y * c + v.x * s),
      angle: v.angle * (kind === "rice" ? 1.85 : 0.49),
      size,
    }));
  }
  export const onion = scatter("onion", 23, 0.3, 0.86),
    carrot = scatter("carrot", 20, 1.9, 0.86),
    peas = scatter("pea", 22, 4, 1.13),
    aromatic = scatter("aromatic", 28, 2.4, 0.93);
  export const whites = scatter("white", 14, 3.8, 0.89),
    greens = scatter("green", 16, 2.2, 0.96),
    grains = scatter("rice", 148, 1.1, 1);
  export const chicken = scatter("chicken", 19, 0.8, 0.83),
    eggs = scatter("egg", 22, 3.3, 1);
  export const additions = [
    ...onion,
    ...aromatic,
    ...carrot,
    ...peas,
    ...whites,
    ...chicken,
    ...eggs,
    ...greens,
  ].sort((a, b) => a.y - b.y);
  export const brownBits = [
    [-54, -5],
    [-42, 2],
    [-29, -8],
    [-15, 7],
    [3, 12],
    [13, -4],
    [29, 5],
    [46, -6],
    [60, 1],
  ];
  export type Site = (typeof grains)[number];
  export function orbit(x: number, y: number, a: number) {
    return {
      x: x * Math.cos(a) - y * 4.75 * Math.sin(a),
      y: y * Math.cos(a) + (x / 4.75) * Math.sin(a),
    };
  }
  export function bedY(s: Site) {
    return s.y - 4 - 7 * (1 - (s.x / 79) ** 2);
  }
</script>

{#snippet piece(kind: Kind, i: number, cook: number, tone = 0)}
  {#if kind === "chicken"}{@render cube(cook, 0)}
  {:else if kind === "egg"}
    <path
      d="M-7 1 Q-9 -2 -5 -4 Q-4 -8 0 -5 Q4 -7 5 -3 Q9 -2 7 2 Q7 4 3 4 Q0 7 -3 4 Q-7 6 -7 1Z"
      fill={i % 3 ? "#f3c35d" : "#ebad43"}
      stroke="#b5853c"
      stroke-width="1.1"
    />
    <path
      d="M-5 0 q0 -3 3 -2 q1 -3 4 -2 M1 2 l3 -1"
      fill="none"
      stroke="#ffe49a"
      stroke-width="1.65"
    />
  {:else if kind === "onion"}<g
      opacity={1 - 0.24 * cook}
      transform="scale(1 {1 - 0.23 * cook})">{@render onionDie()}</g
    >
  {:else if kind === "carrot"}
    <path
      d="M-4.9 -2.7 l3 -2.5 6.7 1.5 .4 6.2 -3.2 2.2 -6.4 -1.6Z"
      fill="#ed8a38"
      stroke="#ae5d30"
      stroke-width="1.1"
    /><path
      d="M-4 -2.8 l2.4 -1.7 5.3 1 -2.7 1.8Z"
      fill="#ffb45c"
      stroke="none"
    />
  {:else if kind === "pea"}{@render pea()}
  {:else if kind === "aromatic"}{@render bite("garlic", i, 0, i % 2 ? 0.44 : 0)}
  {:else if kind === "white" || kind === "green"}{@render ring(
      kind === "green" ? 1 : 0,
    )}
  {:else if kind === "rice"}
    <path
      d="M-4.7 .6 Q-3.8 -1.3 -.5 -1.65 Q3.8 -2.05 4.7 -.6 Q4.5 .75 1 1.48 Q-3.2 2.2 -4.7 .6Z"
      fill={"hsl(" +
        (44 - 13 * tone) +
        " " +
        (49 + 8 * tone) +
        "% " +
        (92 - 23 * tone + (i % 3)) +
        "%)"}
      stroke={"hsl(" + (41 - 11 * tone) + " 32% " + (71 - 18 * tone) + "%)"}
      stroke-width=".58"
    />
  {/if}
{/snippet}
{#snippet riceBase(tone: number)}
  <path
    d="M-81 2 C-83 -6 -71 -11 -62 -13 Q-49 -22 -34 -19 Q-23 -26 -12 -24 Q3 -29 17 -24 Q30 -26 45 -19 Q59 -19 68 -11 Q80 -9 81 0 Q85 9 67 11 Q53 17 34 15 Q18 21 3 17 Q-13 22 -33 17 Q-56 18 -66 12 Q-79 12 -81 2Z"
    fill={"hsl(" + (44 - 13 * tone) + " 48% " + (84 - 25 * tone) + "%)"}
    stroke={"hsl(" + (42 - 14 * tone) + " 34% " + (70 - 22 * tone) + "%)"}
    stroke-width="1.1"
  />
{/snippet}
{#snippet stirrer(t: number, x: number, y: number, angle = 0)}
  {@const down = ease(t, 0, 0.11) - ease(t, 0.86, 1)}
  {#if down > 0}<g
      opacity={Math.min(1, down * 3)}
      transform="translate({x + 16 * (1 - down)} {y -
        45 * (1 - down)}) rotate({angle}) scale(.78)">{@render spatula()}</g
    >{/if}
{/snippet}
{#snippet drizzle(t: number, x: number, y: number, color: string, travel = 0)}
  {@const tilt = ease(t, 0.06, 0.24) - ease(t, 0.69, 0.88)}
  {@const pour = ease(t, 0.21, 0.65)}
  {@const retreat = ease(t, 0.75, 0.99)}
  {@const left = x + travel * pour}
  {@const head = ease(t, 0.19, 0.28)}
  {@const tail = ease(t, 0.63, 0.72)}
  {#if t >= 0 && t < 1}
    {#if head > tail}<path
        d="M{left + 3 * tail} {mix(y - 48, y, tail)} Q{left + 1} {mix(
          y - 48,
          y,
          (head + tail) / 2,
        )} {left + 3 * head} {mix(y - 48, y, head)}"
        stroke={color}
        fill="none"
        stroke-width="3.4"
      />{/if}
    <g
      transform="translate({left + 38 * retreat} {y -
        48 -
        43 * retreat}) rotate({42 * tilt}) scale(.76) translate(-30 0)"
      opacity={1 - retreat}>{@render bowl(color, 1 - pour)}</g
    >
  {/if}
{/snippet}
{#snippet crumbs(fraction: number)}
  {#each brownBits as xy, i (xy)}<g
      opacity={fraction}
      transform="translate({xy[0]} {xy[1]}) rotate({i * 21})"
      ><path
        d="M-3.6 -.4 l2.1 -1.8 2.9 .8 2.2 -.3 .5 2.3 -2.3 .8 -4.6 -.5Z"
        fill="#a16e44"
        stroke="#6e4b38"
        stroke-width=".8"
      /></g
    >{/each}
{/snippet}
