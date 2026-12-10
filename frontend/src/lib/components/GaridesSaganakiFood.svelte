<svelte:options namespace="svg" />

<script module lang="ts">
  import { shrimp } from "./JamaicanPepperShrimpFood.svelte";
  import { chopped } from "./ChickenCouscousFood.svelte";
  import { seasoning } from "./BahiaStyleMoquecaPrawnStewFood.svelte";
  import { chunk } from "./RatatouilleFood.svelte";
  import { sites } from "./MejadraKitchen.svelte";
  import { ease, mix, onionDie, part, spoon } from "./ZucchiniKitchen.svelte";
  import { stream } from "./OssobucoFood.svelte";
  export { anatomy, body, legs, armour, cheese, vegetable, sauce, oilSpoon };
  export const fish = [
    [-30, -6, 9],
    [17, -7, 174],
    [-13, 6, 171],
    [32, 5, -11],
  ];
  export const cubes = [
    [-37, 0, 9],
    [-14, -8, -14],
    [4, 2, 6],
    [27, -5, -9],
    [-22, 6, 4],
    [32, 6, 15],
    [0, -9, 10],
    [13, 8, -11],
  ];
  export const vegetables = sites(46).map((s) => ({
    ...s,
    kind:
      s.i < 17
        ? "onion"
        : s.i < 25
          ? "parsley"
          : s.i < 31
            ? "garlic"
            : "tomato",
  }));
  const legLine =
    "M-30 2 Q-32 10 -41 13 M-26 3 Q-28 11 -35 14 M-21 4 Q-20 10 -27 13 M-15 3 Q-15 9 -21 12";
  // The cut-out follows the back from the collar to the base of the tail fan.
  const jacket =
    "M-26 -9 Q-22 -13 -14 -21 L12 -20 Q35 -7 25 15 L19 15 L14 12 Q18 6 13 3 Q6 -2 -1 1 Q-15 7 -22 5 Q-18 -1 -26 -9Z";
  export function orbit(x: number, y: number, turn: number) {
    const a = turn * 2 * Math.PI;
    return [
      x * Math.cos(a) - 3.8 * y * Math.sin(a),
      (x * Math.sin(a)) / 3.8 + y * Math.cos(a),
    ];
  }
  export const stock = "#dbaf78";
  export const red = (thick: number, thin = 0) =>
    `rgb(${mix(202, 160, thick) + 17 * thin} ${mix(91, 53, thick) + 18 * thin} ${mix(55, 37, thick) + 9 * thin})`;
</script>

{#snippet anatomy(id: string)}
  <defs>
    <g id="{id}-whole">{@render shrimp(1, 0)}</g>
    <clipPath id="{id}-ends">
      <path
        d="M-67 -19 H-25 V-8 Q-18 -1 -22 5 L-34 5.8 Q-42 5.8 -44 0 L-53 4 H-67Z"
      />
      <path
        d="M17 7 Q24 10 20 15 Q17 22 5 23 L9 18 L1 17 Q5 13 12 14 Q7 12 6 8 Q12 7 16 11Z"
      />
    </clipPath>
    <clipPath id="{id}-jacket"><path d={jacket} /></clipPath>
    <g id="{id}-flesh">
      <path
        d="M-25 -8 Q-17 -17 -5 -15 Q8 -17 18 -6 Q27 4 21 13 L18 15 L14 12 Q19 5 12 1 Q4 -4 -4 1 Q-16 7 -23 5Z"
        fill="#ffdfc5"
        stroke="#d29072"
        stroke-width="1.2"
      />
      <path
        d="M-18 -11 Q-12 -7 -12 1 M-7 -13 Q-1 -9 -2 -3 M3 -12 Q9 -10 10 -4 M14 -7 Q19 -4 18 2"
        stroke="#eda48a"
        stroke-width="2"
        fill="none"
      />
      <path
        d="M-20 -7 q5 -6 11 -6 M0 -10 q4 0 7 3"
        fill="none"
        stroke="#fff8e4"
        stroke-width="1.9"
      />
      <use href="#{id}-whole" clip-path="url(#{id}-ends)" />
    </g>
  </defs>
{/snippet}
{#snippet body(id: string)}<use href="#{id}-flesh" />{/snippet}
{#snippet legs()}<path
    d={legLine}
    fill="none"
    stroke="#ac5c38"
    stroke-width="1.7"
  />{/snippet}
{#snippet armour(id: string)}<use
    href="#{id}-whole"
    clip-path="url(#{id}-jacket)"
  />{/snippet}

{#snippet cheese(melt = 0)}
  <g
    transform="scale({1 + 0.14 * melt} {1 - 0.23 * melt})"
    stroke-width=".8"
    stroke-linejoin="round"
  >
    <path
      d="M-5 -2 L-2 -5 5.4 -4.5 5.2 2.4 2.3 5.1 -5 4.2Z"
      fill="#ecdfc3"
      stroke="#a5987d"
    />
    <path
      d="M-5 -2 L-2 -5 5.4 -4.5 2.4 -1.5Z"
      fill="#fffae9"
      stroke="#b8aa91"
    />
    <path
      d="M2.4 -1.5 L5.4 -4.5 5.2 2.4 2.3 5.1Z"
      fill="#d5c7aa"
      stroke="#b3a68a"
    />
    <path
      d="m-3 1 .8 -.35 m1.7 2 .8 -.4 m-2 -6 .6 -.25"
      stroke="#bdae90"
      fill="none"
    />
  </g>
{/snippet}
{#snippet vegetable(kind: string, i: number, soft = 1)}
  {#if kind === "onion"}<g
      opacity={1 - 0.43 * soft}
      transform="scale(.64 {0.6 - 0.16 * soft})">{@render onionDie()}</g
    >
  {:else if kind === "tomato"}<g transform="scale(.69 .52)"
      >{@render chunk("tomato", i, soft)}</g
    >
  {:else if kind === "parsley"}<g transform="scale(.53)">{@render chopped()}</g>
  {:else}<g transform="scale(.72)">{@render seasoning("garlic", i)}</g>{/if}
{/snippet}
{#snippet sauce(thick: number, thin: number, level = 1)}
  {@const r = Math.sqrt(level)}
  <g
    transform="translate(0 {2.7 * thick * (1 - thin)}) scale({r *
      (1 - 0.09 * thick + 0.08 * thin)} {r * (1 - 0.19 * thick + 0.17 * thin)})"
  >
    <ellipse rx="60" ry="14.7" fill={red(thick, thin)} stroke="none" />
    <path
      d="M-48 -4 q8 -5 20 -5 m49 19 q14 -.5 20 -4"
      stroke="#eaa27c"
      stroke-width={1.8 - 0.5 * thick}
      fill="none"
    />
    <path
      d="M-32 3 q9 -4 17 -1 t17 -2 m7 -5 q8 -2 14 -.2"
      opacity={thick * (1 - thin)}
      fill="none"
      stroke="#bd694c"
      stroke-width="2.6"
    />
  </g>
{/snippet}
{#snippet oilSpoon(
  t: number,
  x: number,
  y: number,
  landing: number,
  color = "#d9b746",
)}
  {@const tilt = ease(t, 0.06, 0.3) - ease(t, 0.74, 0.91)}
  {@const exit = ease(t, 0.81, 1)}
  {@const left = 1 - part(t, 0.27, 0.68)}
  {#if t < 1}
    {@render stream(
      x,
      y,
      x - 2,
      landing,
      color,
      3.8,
      ease(t, 0.24, 0.33) - ease(t, 0.65, 0.73),
    )}
    <g
      transform="translate({x + 16 * exit} {y - 16 * exit}) rotate({-46 *
        tilt}) scale(.70) translate(12 -3)"
      opacity={1 - exit}
    >
      {@render spoon()}<ellipse
        rx={10.7 * left}
        ry={4.5 * left}
        transform="rotate(-20)"
        fill={color}
        stroke="none"
      />
    </g>
  {/if}
{/snippet}
