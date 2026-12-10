<svelte:options namespace="svg" />

<script module lang="ts">
  import { ease, mix } from "./ZucchiniKitchen.svelte";
  export {
    potato,
    mash,
    curd,
    filling,
    cloth,
    flour,
    sheet,
    pierog,
    steam,
    bubbles,
    plate,
  };
  export const rounds = [91, 160, 229];
  export const doughColor = "#f1dab0";
  export function seam(t: number) {
    return { x: -31 * Math.cos(Math.PI * t), y: -21 * Math.sin(Math.PI * t) };
  }
  const pleats = [0.07, 0.18, 0.29, 0.4, 0.51, 0.62, 0.73, 0.84, 0.95];
  const crumbs = [
    [-9, 1],
    [-5, -4],
    [2, -5],
    [6, -1],
    [-1, 2],
    [9, 2],
  ];
  const dust = Array.from({ length: 72 }, (_, i) => ({
    x: 63 + ((i * 73) % 193),
    y: 94 + ((i * 29) % 61),
    r: 0.7 + (i % 3) * 0.3,
  }));
</script>

{#snippet potato(skin = false)}
  <path
    d="M-34 2 C-35 -13 -24 -22 -12 -20 C-4 -19 -2 -23 10 -22 C25 -22 36 -11 35 4 C34 17 21 22 9 21 C-5 20 -15 25 -26 17 Q-34 13 -34 2Z"
    fill={skin ? "#ae8052" : "#f1d89b"}
  />
  <path
    d="M-25 -5 Q-17 -15 -10 -13 M11 15 q12 0 16 -9"
    fill="none"
    stroke={skin ? "#c9a477" : "#d6ba7c"}
    stroke-width="2"
  />
  {#if skin}<g fill="#7e603d" stroke="none"
      ><ellipse cx="-19" cy="6" rx="1.7" ry="1.3" /><circle
        cx="5"
        cy="-10"
        r="1.5"
      /><ellipse cx="19" cy="4" rx="2" ry="1.4" /></g
    >{/if}
{/snippet}

{#snippet mash()}
  <path
    d="M-32 4 Q-36 -2 -28 -6 Q-26 -13 -19 -11 Q-17 -17 -8 -14 Q-3 -21 4 -16 Q14 -17 16 -11 Q23 -13 26 -6 Q33 -7 33 0 Q39 9 17 11 Q-5 15 -23 10 Q-34 11 -32 4Z"
    fill="#eccf91"
    stroke="#aa8c5a"
  />
  <path
    d="M-25 0 q5 -6 11 -5 m4 -4 q6 -5 11 -2 M4 3 q7 -5 13 -4"
    fill="none"
    stroke="#fff0c1"
    stroke-width="2.4"
  />
{/snippet}

{#snippet curd()}
  <path
    d="M-6 2 l1 -5 4 -2 5 1 3 5 -4 3 -6 1Z"
    fill="#fcf3dc"
    stroke="#b6ab8e"
    stroke-width="1.2"
  />
  <path d="M-3 -1 l3 2 3 -1" stroke="#d5ccb3" fill="none" stroke-width="1" />
{/snippet}

{#snippet filling()}
  <path
    d="M-14 2 Q-15 -4 -10 -4 Q-11 -9 -5 -8 Q-1 -13 5 -9 Q9 -10 10 -5 Q17 -3 15 3 Q11 9 -3 8 Q-13 8 -14 2Z"
    fill="#d9c495"
    stroke="#a48d66"
    stroke-width="1.2"
  />
  {#each crumbs as [x, y], i (x)}<path
      d="M{x - 1} {y} l1 -2 3 1 -1 3Z"
      fill={i % 3 === 0 ? "#b19360" : "#f4e9cd"}
      stroke="none"
    />{/each}
{/snippet}

{#snippet cloth()}
  <path
    d="M-55 -13 Q-38 -19 -16 -18 Q10 -24 42 -18 L61 -9 L66 24 L46 19 L35 25 L18 20 L8 25 L-17 20 L-31 25 L-45 18 L-62 23Z"
    fill="#e9eee2"
  />
  <path
    d="M-48 -11 l-7 29 M-42 -12 l-6 30 M-55 10 Q-24 5 7 11 T62 10"
    fill="none"
    stroke="#759a9a"
    stroke-width="2.3"
  />
  <path
    d="M-26 17 l5 -15 M15 18 l-2 -18 M40 17 l-5 -16"
    fill="none"
    stroke="#b6c4b8"
    stroke-width="1.7"
  />
{/snippet}

{#snippet flour()}
  <g fill="#f7ead1" stroke="none"
    >{#each dust as fleck (fleck)}<ellipse
        cx={fleck.x}
        cy={fleck.y}
        rx={fleck.r * 1.7}
        ry={fleck.r}
      />{/each}</g
  >
{/snippet}

{#snippet sheet()}
  <path
    d="M52 119 C45 102 66 91 91 89 C114 83 145 87 166 84 C188 82 206 90 225 88 C250 89 270 95 272 110 Q285 131 261 145 C231 156 206 147 181 152 C151 158 130 147 108 151 C83 152 58 147 52 134 Q47 127 52 119Z"
    fill={doughColor}
  />
{/snippet}

{#snippet pierog(fold = 1, seal = 1, load = 1)}
  <!-- Far half stays on the board. The near half turns over the mound; its lip then follows the far edge. -->
  <path
    d="M-31 0 A31 21 0 0 1 31 0 Q20 9 0 6 Q-17 10 -31 0Z"
    fill={doughColor}
  />
  {#if load > 0}<g transform="translate(0 -3) scale({load})"
      >{@render filling()}</g
    >{/if}
  {@const y = mix(27, -25, fold)}
  <path
    d="M-31 0 C-30 {y * 0.63} -17 {y} 0 {y} C18 {y} 30 {y * 0.63} 31 0 Q17 {7 *
      fold} 0 {5 * fold} Q-17 {8 * fold} -31 0Z"
    fill={fold > 0.5 ? "#f4ddb3" : doughColor}
    stroke="#aa875e"
    stroke-width="1.7"
  />
  {#if fold > 0.55}
    <g opacity={ease(fold, 0.55, 1)}>
      <path
        d="M-30 -1 A30 21 0 0 1 30 -1"
        stroke="#927050"
        stroke-width="2.8"
        fill="none"
      />
      {#if seal > 0}<path
          d="M-30 -1 A30 21 0 0 1 30 -1"
          pathLength="1"
          stroke-dasharray="{seal} 2"
          stroke="#e9c997"
          stroke-width="4"
          fill="none"
        />{/if}
      {#each pleats as t (t)}{#if t < seal}{@const p = seam(t)}<path
            d="M{p.x * 0.99} {p.y - 2} l{-p.x * 0.055} {1.8 - p.y * 0.065}"
            stroke="#ba986e"
            stroke-width="1.2"
            fill="none"
          />{/if}{/each}
      <path
        d="M-17 -8 q9 -8 19 -8"
        fill="none"
        stroke="#fff1cd"
        stroke-width="2"
      />
    </g>
  {/if}
{/snippet}

{#snippet steam(t: number, strength: number)}
  <g opacity={0.75 * strength} stroke="#c5b59d" stroke-width="1.8" fill="none">
    {#each [-18, 0, 20] as x (x)}{@const w = 3 * Math.sin(t * 13 + x)}<path
        d="M{x} -3 q{6 + w} -6 2 -12 t{w} -11"
      />{/each}
  </g>
{/snippet}

{#snippet bubbles(t: number, intensity: number)}
  {#each [-46, -27, -10, 12, 28, 47] as x, i (x)}{@const f =
      (t * 4 + i * 0.213) % 1}<ellipse
      cx={160 + x}
      cy={111 + ((i * 7) % 14) - 5}
      rx={1 + f * 3 * intensity}
      ry={0.8 + f * 1.4 * intensity}
      fill="none"
      stroke="#e3f5ed"
      stroke-width="1.6"
      opacity={(1 - f * 0.8) * intensity}
    />{/each}
{/snippet}

{#snippet plate()}
  <ellipse rx="67" ry="22" fill="#d8e6e2" /><ellipse
    rx="56"
    ry="15.5"
    fill="#f5f4e7"
    stroke="#95afac"
    stroke-width="1.6"
  />
{/snippet}
