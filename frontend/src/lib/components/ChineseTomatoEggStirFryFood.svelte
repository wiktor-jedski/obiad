<svelte:options namespace="svg" />

<script module lang="ts">
  import { bowl, ease, mix, part } from "./ZucchiniKitchen.svelte";
  import { yolk } from "./EggYolk.svelte";
  import { sites } from "./MejadraKitchen.svelte";
  import { longGrain } from "./CurryRiceWithChickenFood.svelte";
  export { wedge, curd, eggBowl, oil, eggSheet, juice, crumbs, rice };

  const yolks = [
    [-41, -1],
    [-19, -5],
    [7, -6],
    [33, -0.5],
    [-5, 4],
  ];
  const foam = sites(22);
  const grains = sites(50).sort((a, b) => a.y - b.y);
  export const eggSites = [
    [-52, -13],
    [-21, -15],
    [12, -13],
    [45, -12],
    [-66, 0],
    [-36, 1],
    [-5, 0],
    [26, 1],
    [58, 1],
    [-49, 13],
    [-17, 14],
    [14, 14],
    [48, 13],
  ].map(([x, y], i) => ({ x, y, i, angle: ((i * 17) % 21) - 10 }));
  export const tomatoes = [
    [-46, -13, 13],
    [-10, -16, -7],
    [30, -15, 17],
    [57, -8, -16],
    [-65, -1, -12],
    [-29, -2, 8],
    [9, -1, -9],
    [43, 2, 9],
    [-52, 12, 17],
    [-17, 14, -5],
    [20, 14, 12],
    [56, 12, -16],
  ].map(([x, y, angle], i) => ({ x, y, angle, i }));
  export const garnish = sites(19);
  export const scraps = [
    [-43, 3],
    [-37, 6],
    [-18, -9],
    [6, -4],
    [36, 9],
    [42, 8],
  ];

  // Coordinates after the scraper gathers the egg into soft folds.
  export function foldedX(x: number) {
    return x * 0.9 + 7;
  }
  export function swivel(x: number, y: number, a: number) {
    return {
      x: x * Math.cos(a) - 3.4 * y * Math.sin(a),
      y: (x * Math.sin(a)) / 3.4 + y * Math.cos(a),
    };
  }
  export type Pose = { x: number; y: number; k: number; a: number };
  export function world(p: Pose, x: number, y: number) {
    const a = (p.a * Math.PI) / 180;
    return {
      x: p.x + p.k * (x * Math.cos(a) - y * Math.sin(a)),
      y: p.y + p.k * (x * Math.sin(a) + y * Math.cos(a)),
    };
  }
  // Stay on the source until sliding, cross its near lip, then settle on the plate.
  export function slide(
    t: number,
    from: { x: number; y: number },
    lip: { x: number; y: number },
    to: { x: number; y: number },
  ) {
    const glide = ease(t, 0, 0.54),
      fall = part(t, 0.54, 1);
    return {
      x: mix(mix(from.x, lip.x, glide), to.x, fall),
      y: mix(mix(from.y, lip.y, glide), to.y, fall * fall),
    };
  }
</script>

{#snippet wedge(soft = 0)}
  <g
    transform="scale({1 + 0.055 * soft} {1 - 0.14 * soft})"
    stroke-width="1.05"
    stroke="#9f3c2b"
  >
    <path
      d="M-18 2 Q-13 0 -7 -5 Q-2 -10 3 -8 L17 -.5 Q19 2 15 5 C5 12 -9 12 -17 5Z"
      fill={`hsl(${9 - 3 * soft} 67% ${47 - 6 * soft}%)`}
    />
    <path
      d="M-17 2.2 Q-9 -.5 -4 -6 Q-.7 -10 3 -8 L17 -.5 Q12 4 4 6 Q-9 9 -17 2.2Z"
      fill={`hsl(${15 - 4 * soft} 85% ${65 - 6 * soft}%)`}
    />
    <path
      d="M-11 2.8 Q-6 2 -1 -4 Q1 -6 3 -5 Q4 -.4 -.4 2.2 Q-5 5 -11 2.8Z M4 -.8 Q7 -3 13 -.2 Q9 3 3.2 4.1Z"
      fill="#c6432b"
      stroke="none"
    />
    <path
      d="M-6.5 2 l1.6 -.7 m2 -1.3 1.3 -1.1 M6.8 1.5 l1.9 -.8"
      stroke="#ffcc7c"
      stroke-width="1.55"
      fill="none"
    />
    <path d="M-11 6.4 q7 3 13 1.8" stroke="#f77a50" fill="none" />
    {#if soft > 0}<path
        opacity={soft}
        d="M5.5 -4.7 l3 1.5 m-.2 8.6 3.1 -1.2"
        stroke="#ffd19a"
        fill="none"
      />{/if}
  </g>
{/snippet}

{#snippet curd(i: number)}
  <g transform="scale({i % 2 ? 1 : -1} 1)" stroke="#bc853d" stroke-width="1.05">
    <path
      d="M-17 2 Q-18 -2 -12 -3 Q-12 -7 -6 -6 Q-.5 -10 5 -5 Q8 -5 11 -3 Q15 -3 18 .6 Q20 3 14 5 Q10 7 6 6 Q2 9 -3 7 Q-9 9 -12 5 Q-16 5 -17 2Z"
      fill={i % 3 === 0 ? "#f4cb63" : "#f9d56d"}
    />
    <path
      d="M-14 .5 q3 -4 7 -2 q3 3 8 .1 q4 -4 9 -1.8 M-4 5 q4 1 7 -1.4 q3 -1.6 6 -.8"
      fill="none"
      stroke="#dfac4a"
      stroke-width="1.5"
    />
    <path
      d="M-10 -3 q4 -2.7 7 -1 m5 .3 q2.5 -1 4.3 -.3 M5 4 l3 -1.1"
      stroke="#fff2bd"
      stroke-width="1.7"
      fill="none"
    />
  </g>
{/snippet}

{#snippet eggBowl(beaten: number, level = 1, swirl = 0)}
  {@render bowl()}
  {#if level > 0}
    <g
      transform="translate({12 * (1 - level)} {3 *
        (1 - level)}) scale({Math.sqrt(level)} {level})"
    >
      <ellipse
        rx="63.2"
        ry="13.1"
        fill={`hsl(${46 - 3 * beaten} ${44 + 46 * beaten}% ${84 - 19 * beaten}%)`}
        stroke="#bf9c5e"
        stroke-width="1.1"
      />
      {#each yolks as [x, y], i (x)}
        {@const broken = ease(beaten, 0.065 * i, 0.65 + 0.067 * i)}
        {#if broken < 1}<g
            transform="translate({x +
              8 * Math.sin(swirl * 22 + i) * broken} {y}) scale({1 +
              broken * 0.64} {1 - broken})">{@render yolk(0, 0, 1.04)}</g
          >{/if}
      {/each}
      {#if swirl > 0 && swirl < 1}<path
          d="M-44 1 Q-35 -7 -7 -7 Q22 -9 34 -3 Q48 4 15 6 Q-14 8 -23 3 Q-28 0 -4 -.3"
          transform="translate({4 * Math.sin(swirl * 24)} 0)"
          fill="none"
          stroke="#fff1b7"
          stroke-width="1.7"
          opacity={Math.sin(Math.PI * swirl)}
        />{/if}
      <g opacity={beaten} fill="#ffebb2" stroke="#ceaa55" stroke-width=".65"
        >{#each foam as s (s.i)}<ellipse
            cx={55 * s.x}
            cy={11 * s.y}
            rx={1 + (s.i % 3) * 0.55}
            ry={0.65 + (s.i % 3) * 0.27}
          />{/each}</g
      >
    </g>
  {/if}
{/snippet}

{#snippet oil(amount: number, sesame = false)}
  {#if amount > 0}<g transform="translate(158 120) scale({Math.sqrt(amount)})"
      ><path
        d="M-32 1 Q-40 -5 -25 -7 Q-14 -7 -5 -11 Q12 -13 26 -6 Q44 -3 40 2 Q36 9 14 9 Q4 12 -17 8 Q-31 6 -32 1Z"
        fill={sesame ? "#ab7834" : "#c3a857"}
        stroke="#987b42"
        stroke-width="1.1"
      /><path
        d="M-27 -2 q6 -3 15 -3 m23 11 14 -2"
        fill="none"
        stroke="#f4d781"
        stroke-width="1.5"
      /></g
    >{/if}
{/snippet}

{#snippet eggSheet(set: number)}
  <ellipse rx="86" ry="25" fill="#f9d77c" stroke="#c49d4c" stroke-width="1.2" />
  <ellipse rx={84 - 11 * set} ry={24 - 7 * set} fill="#eebb4f" stroke="none" />
  <path
    d="M-69 -3 q11 -9 35 -10 m55 26 q23 -1 34 -7"
    fill="none"
    stroke="#fff0ad"
    stroke-width="2.1"
  />
  {#if set > 0}<path
      d="M-73 7 q7 8 23 9 q9 5 18 2 M-47 -16 q6 -3 16 -3 M38 -14 q12 1 17 4"
      fill="none"
      stroke="#fff1bf"
      stroke-width="2.4"
      opacity={set}
    />{/if}
{/snippet}

{#snippet juice(amount: number)}
  {#if amount > 0}<g transform="scale({Math.sqrt(amount)})"
      ><path
        d="M-79 -4 C-80 -15 -45 -19 -25 -19 Q8 -28 46 -18 Q76 -15 80 -5 C91 7 63 18 40 19 Q8 28 -21 22 C-46 22 -83 15 -79 -4Z"
        fill="#cd633a"
        stroke="#a45330"
        stroke-width="1.1"
      /><path
        d="M-65 -4 q8 -6 16 -7 M41 13 q14 -2 22 -6"
        fill="none"
        stroke="#f49b5c"
        stroke-width="1.8"
      /></g
    >{/if}
{/snippet}

{#snippet crumbs(wipe = -100)}
  {#each scraps as [x, y], i (x)}{#if x > wipe}<path
        transform="translate({x} {y}) rotate({i * 23}) scale({i % 2
          ? 0.62
          : 1})"
        d="M-5 0 q2 -3.4 4 -2 q3 -2 5 .4 l-2 2.7 q-4 2 -7 -.8Z"
        fill="#f2d580"
        stroke="#ab975f"
        stroke-width=".7"
      />{/if}{/each}
{/snippet}

{#snippet rice()}
  <path
    d="M-47 4 Q-50 -2 -42 -7 Q-39 -14 -31 -15 Q-26 -21 -16 -21 Q-9 -28 0 -24 Q9 -28 18 -22 Q28 -23 35 -16 Q46 -13 46 -6 Q53 -.5 47 5 Q37 15 5 16 Q-30 18 -47 4Z"
    fill="#fff7de"
    stroke="#c5b898"
    stroke-width="1.3"
  />
  {#each grains as s (s.i)}<g
      transform="translate({44 * s.x} {-4 + 18 * s.y}) rotate({s.angle -
        11 * s.x}) scale(.72)">{@render longGrain(s.i, 1, 0)}</g
    >{/each}
{/snippet}
