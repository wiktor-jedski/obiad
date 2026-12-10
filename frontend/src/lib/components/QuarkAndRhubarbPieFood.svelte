<svelte:options namespace="svg" />

<script module lang="ts">
  import { tin } from "./RadishPieFood.svelte";
  export {
    springform,
    roll,
    logSkin,
    face,
    rhubarb,
    chunk,
    rectangle,
    toppings,
  };
  export const rolls = [0, 1, 2, 3, 4, 5, 6];
  // The baking order goes from the centre out; draw back to front after landing.
  export const ring = [
    [0, 0],
    [-26, -26],
    [26, -26],
    [52, 0],
    [26, 26],
    [-26, 26],
    [-52, 0],
  ];
  export const backToFront = [1, 2, 6, 0, 3, 5, 4];
  export const fruit = Array.from({ length: 21 }, (_, i) => ({
    x: 78 + (i % 7) * 27 + ((i * 3) % 9),
    y: 98 + Math.floor(i / 7) * 18 + ((i * 5) % 9),
    a: ((i * 17) % 47) - 23,
  }));
  export const spice = Array.from({ length: 61 }, (_, i) => ({
    x: 72 + ((i * 83) % 177),
    y: 93 + ((i * 41) % 51),
  }));
  const spiral =
    "M15.9 .8 C16.2 -7 5.2 -11.9 -5.8 -8.7 C-15.5 -6 -16.3 .4 -11.7 4.7 C-6.3 10.1 5.7 9 10.3 4.7 C15.3 -.5 8.6 -6.5 .4 -5.7 C-7.5 -5.7 -10 -1.1 -6.2 2.5 C-2.7 5.3 4.6 4.7 5.2 1.3 C5.8 -1.6 1.4 -2.6 -.2 -.5";
</script>

{#snippet rhubarb(i: number)}
  <path
    d="M0 -4.7 Q35 -5.7 75 -5 Q110 -4.2 150 -5.2 L151 4 Q111 4.6 71 4.2 Q30 5.5 0 5Z"
    fill={i ? "#cd526a" : "#d96577"}
    stroke="#92485a"
    stroke-width="1.2"
  />
  <path
    d="M1 -3.2 Q37 -4.4 78 -3.7 T149 -4"
    stroke={i ? "#c2bb79" : "#d4c591"}
    fill="none"
    stroke-width="2.3"
  />
  <path
    d="M2 1.2 Q44 -.5 78 1 T150 .4"
    stroke="#efa2a1"
    fill="none"
    stroke-width="1.35"
  />
{/snippet}

{#snippet chunk(i: number)}
  <path
    d="M-6.5 -1.7 L-3.1 -4.6 Q.7 -6.4 5.7 -3.6 L6.9 .7 3.2 3.6 -4.7 2.5Z"
    fill={i % 3 === 0 ? "#d57c78" : "#cc576c"}
    stroke="#994d5c"
    stroke-width="1.05"
  />
  <path
    d="M-6.5 -1.7 Q-4.3 -4.1 -.7 -2.7 L1 1.2 Q-.5 3.6 -4.7 2.5Z"
    fill="#e9b29a"
    stroke="#b36670"
    stroke-width=".8"
  />
  <path d="M-.4 -3.7 L3 -4.4" stroke="#dbbf8b" fill="none" stroke-width="1.3" />
{/snippet}

{#snippet rectangle()}
  <path
    d="M67 77 Q99 74 157 76 Q210 74 250 77 Q254 77 255 83 L259 144 Q260 151 252 152 Q205 154 153 152 Q105 154 66 152 Q60 152 61 146 L63 84 Q62 79 67 77Z"
    fill="#f0d7a4"
    stroke="#b08f62"
  />
  <path
    d="M66 144 q2 5 10 5 m114 0 40 -.4 M75 80 q26 -1 42 -.7"
    stroke="#fae9c2"
    fill="none"
    stroke-width="2.1"
  />
{/snippet}

{#snippet toppings()}
  {#each fruit as f, i (f)}<g transform="translate({f.x} {f.y}) rotate({f.a})"
      >{@render chunk(i)}</g
    >{/each}
  {#each spice as s, i (s)}<ellipse
      cx={s.x}
      cy={s.y}
      rx={i % 2 ? 0.95 : 1.45}
      ry=".88"
      fill={i % 2 ? "#a16a48" : "#fff7dd"}
      stroke="none"
    />{/each}
{/snippet}

{#snippet logSkin()}
  <path
    d="M-97 -8 Q-95 -14 -87 -14.5 Q-40 -17 1 -15 Q46 -16.7 92 -14.5 Q99 -14 99 -5 L99 9 Q96 14 87 14 Q40 16 0 14.8 Q-50 17 -91 13.3 Q-99 12 -99 5Z"
    fill="#ecd09e"
    stroke="#a68255"
  />
  <path
    d="M-92 -8 Q-57 -12 -30 -11 M-20 -11 Q1 -12 19 -11 M-83 8 q31 4 52 3 m58 -.2 q31 1 54 -2"
    fill="none"
    stroke="#f9e6bf"
    stroke-width="2"
  />
  <path
    d="M-89 10 Q-50 13 -7 11 Q40 9 78 12"
    stroke="#c2a073"
    stroke-width="1.25"
    fill="none"
  />
{/snippet}

{#snippet face(bake: number, glaze: number)}
  <path
    d="M-18 -.5 C-18.2 -8.4 -9.6 -12.9 .2 -12.6 C10.4 -12.5 18.6 -7.5 18.1 .7 C18.5 7.3 10.9 12.3 .7 12.5 C-10.3 12.5 -18.3 7.3 -18 -.5Z"
    fill={`hsl(${41 - 10 * bake} ${57 + 16 * glaze}% ${80 - 25 * bake - 4 * glaze}%)`}
    stroke={bake > 0.6 ? "#976136" : "#ba946b"}
    stroke-width="1.3"
  />
  <path
    d={spiral}
    fill="none"
    stroke={bake > 0.6 ? "#9f5948" : "#ae8061"}
    stroke-width="3.5"
  />
  <path
    d={spiral}
    fill="none"
    stroke={bake > 0.6 ? "#ffdda0" : "#fcf2d5"}
    stroke-width="2.25"
  />
  <g
    fill={bake > 0.6 ? "#ac4c57" : "#d87982"}
    stroke={bake > 0.6 ? "#914951" : "#b96c6e"}
    stroke-width=".6"
    ><path
      d="m4 -9 3.1 .6 .7 1.6 -2.3 .7 -2.4 -1Z M-12.5 -.2 l2 -2.2 2 .3 -.4 2.2 -2 .9Z M4.5 6.4 l2.6 -1.1 1.4 .9 -.8 1.4 -2.6 .5Z"
    /></g
  >
  {#if glaze > 0}<path
      d="M-13 -6 q3 -4 9 -4 M11 7 l2.4 -2"
      fill="none"
      stroke="#ffebac"
      stroke-width="1.6"
      opacity={glaze * (1 - 0.45 * bake)}
    />{/if}
{/snippet}

<!-- The unfilled tail folds behind the sidewall rather than vanishing off the top. -->
{#snippet roll(tuck: number, puff = 0, bake = 0, glaze = 0)}
  {@const tail = `M14 -1 Q${22 - 1.6 * tuck} ${-1 + 4 * tuck} ${23 - 4 * tuck} ${4 + 4 * tuck} Q${27 - 7 * tuck} ${8 + 5 * tuck} ${28 - 24 * tuck} ${6 + 5 * tuck}`}
  <g transform="scale({1 + 0.25 * puff} {1 + 0.17 * puff})">
    {#if tuck >= 0.48}<path
        d={tail}
        stroke="#b79669"
        stroke-width="5.1"
        fill="none"
      /><path d={tail} stroke="#efdab2" stroke-width="3.2" fill="none" />{/if}
    <path
      d="M-18 -.4 Q-18 -9 0 -12 Q16 -12 18 -.7 L17.5 6.1 Q15 14 .7 16 Q-12.6 16 -17.3 8Z"
      fill={`hsl(${38 - 12 * bake} 55% ${72 - 29 * bake}%)`}
      stroke={bake > 0.6 ? "#935b35" : "#ae8b61"}
      stroke-width="1.3"
    />
    {@render face(bake, glaze)}
    {#if tuck < 0.48}<path
        d={tail}
        stroke="#b79669"
        stroke-width="5.1"
        fill="none"
      /><path d={tail} stroke="#efdab2" stroke-width="3.2" fill="none" />{/if}
  </g>
{/snippet}

{#snippet springform()}
  <g transform="scale(1 1.48)">{@render tin()}</g>
  <!-- Straight removable band with a riveted over-centre spring latch. -->
  <path
    d="M-99 1 Q-93 54 0 55 Q91 55 99 1 L98 18 Q92 65 0 68 Q-88 65 -98 21Z"
    fill="#879fa4"
    stroke="#526a73"
    stroke-width="1.6"
  />
  <path d="M67 43 l-.8 12" stroke="#51666e" stroke-width="2" />
  <g transform="translate(64 49) rotate(-23)"
    ><rect
      x="-9"
      y="-4"
      width="19"
      height="8"
      rx="2"
      fill="#b9c9c7"
      stroke="#566a70"
      stroke-width="1.1"
    /><path
      d="M-3 -1 h13 q4 1 1 4 h-10Z"
      fill="#d5ded5"
      stroke="#637576"
      stroke-width="1"
    /><circle cx="-6" r="1.2" fill="#62777a" stroke="none" /></g
  >
{/snippet}
