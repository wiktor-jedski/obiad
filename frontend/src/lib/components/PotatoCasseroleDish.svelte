<svelte:options namespace="svg" />

<script module lang="ts">
  import { tin } from "./RadishPieFood.svelte";
  import { round } from "./ChickenGratinFood.svelte";
  import { ease, mix, part } from "./ZucchiniKitchen.svelte";

  export { vessel, coating, potatoRound, surface, flakes, flake, portionSide };
  export const columns = [-68, -34, 0, 34, 68];
  export const rows = [-1, 0, 1];
  export const layers = [0, 1];
  export const cavity = "M0 -1 L88.8 -10.8 A94 32 0 0 1 43.5 28.4Z";
  const cursors = [
    [-71, -19, 71],
    [85, 0, -85],
    [-71, 19, 71],
  ];
  export const chips = Array.from({ length: 16 }, (_, i) => {
    const col = i % 8;
    return {
      x: -75 + 22 * col + (i < 8 ? 2 : -1),
      y: (i < 8 ? -9 : 9) + ((i * 7) % 5) - 2,
      a: ((i * 33) % 68) - 34,
    };
  }).sort((a, b) => a.x - b.x);
  export const localX = (layer: number, col: number, row: number) =>
    columns[col] * (row ? 0.91 : 1) +
    (layer ? -2.25 : 2.25) +
    (row === 1 ? 3 : 0);
  export const localY = (layer: number, col: number, row: number) =>
    row * (17 - Math.abs(2 - col) * 2.1) + (layer ? -1.65 : 1.65);
  export function cursor(t: number) {
    const n = Math.min(2, Math.floor(t * 3)),
      f = t * 3 - n;
    const [x, y, endX] = cursors[n];
    const next = cursors[Math.min(n + 1, 2)],
      turn = n < 2 ? ease(f, 0.84, 1) : 0;
    return {
      x: mix(mix(x, endX, ease(f, 0, 0.84)), next[0], turn),
      y: mix(y, next[1], turn) + Math.sin(part(f, 0, 0.84) * Math.PI * 2) * 2,
    };
  }
  export function sprinkle(i: number, layer: number) {
    const x = -77 + (i * 154) / 21;
    return { x, y: ((i * 11 + layer * 7) % 29) - 14 };
  }
  const grains = Array.from({ length: 22 }, (_, i) => i);
</script>

{#snippet vessel()}{@render tin()}{/snippet}

{#snippet coating(coverage: number, garlic: boolean)}
  {#each cursors as row, i (row)}
    {@const count = part(coverage * 3 - i, 0, 0.84)}
    {@const n = ease(count)}
    {#if n > 0}
      {#if !garlic}
        <g fill="none" stroke-linecap="round">
          <path
            d="M{row[0]} {row[1]} Q0 {row[1] +
              (i === 1 ? -2 : 2)} {row[2]} {row[1]}"
            stroke="#e5d6a6"
            stroke-width="26"
            pathLength="1"
            stroke-dasharray="{n} 2"
          />
          <path
            d="M{row[0] * 0.91} {row[1] - 3} Q{row[0] * 0.53} {row[1] +
              1} {row[2] * 0.74} {row[1] - 2}"
            stroke="#f8e8b6"
            stroke-width="2.2"
            pathLength="1"
            stroke-dasharray="{n} 2"
          />
        </g>
      {:else}
        {#each [0, 1, 2, 3, 4, 5, 6, 7, 8, 9] as j (j)}
          {#if n > (j + 0.4) / 10}<path
              transform="translate({mix(
                row[0],
                row[2],
                (j + 0.4) / 10,
              )} {row[1] + ((j * 7) % 11) - 5}) rotate({j * 35})"
              d="M-2.5 0 q1 -2 3 -1.8 l2 .6 -1.2 1.8 -2.6 .8Z"
              fill="#f3e5b9"
              stroke="#b09a69"
              stroke-width=".95"
            />{/if}
        {/each}
      {/if}
    {/if}
  {/each}
{/snippet}

{#snippet potatoRound(gold = 0, index = 0)}
  {@render round()}
  {#if gold > 0}
    <g opacity={gold}>
      <ellipse
        cy="-1.3"
        rx="17.8"
        ry="8.5"
        fill={index % 3 === 0 ? "#daa14e" : "#e8b866"}
        stroke="#b78242"
        stroke-width="1.3"
      />
      <path
        d={index % 2
          ? "M-16 -2 q1 -6 11 -7 l4 1 -4 2 -5 1 -3 3Z M7 2 q4 -2 8 -1 l-4 3Z"
          : "M-13 3 q4 2 12 1 l5 -1 4 1 -4 2 -7 1 -7 -1Z M4 -7 l5 .3 3 2 -5 -.2Z"}
        fill="#b77936"
        stroke="none"
      />
      <path
        d="M-11 -3 q4 -3 10 -3"
        fill="none"
        stroke="#f8d88c"
        stroke-width="1.45"
      />
    </g>
  {/if}
{/snippet}

{#snippet surface(sauce: number, gold = 0)}
  <!-- Cream fills the channels around the rounds, then a thin film glazes the faces. -->
  {#if sauce > 0}
    <ellipse
      rx="94.1"
      ry="31.5"
      fill={`hsl(${44 - 6 * gold} ${62 + 5 * gold}% ${90 - 23 * gold}%)`}
      opacity={0.94 * sauce}
      stroke="none"
    />
  {/if}
  {#each layers as layer (layer)}
    {#each columns as x, col (x)}
      {#each rows as row (row)}
        <g
          transform="translate({localX(layer, col, row)} {localY(
            layer,
            col,
            row,
          )}) rotate({(col + row) * 2}) scale(1.09 .99)"
        >
          {@render potatoRound(layer ? gold : 0, col * 3 + row)}
          {#if sauce > 0 && layer === 1}
            <g opacity={sauce * (1 - gold)}>
              <ellipse
                cy="-1.7"
                rx="17.5"
                ry="7.5"
                fill="#f9efda"
                fill-opacity=".72"
                stroke="none"
              />
              <path
                d="M-12 -2 q4 -5 13 -4 m4 7 6 -2"
                fill="none"
                stroke="#fff9e7"
                stroke-width="2.1"
              />
              <path
                d="m-4 1 .6 -.3 m9 -4 .6 .2"
                fill="none"
                stroke="#9c8060"
                stroke-width="1.45"
              />
            </g>
          {/if}
        </g>
      {/each}
    {/each}
    {#each grains as i (i)}
      {@const pos = sprinkle(i, layer)}
      <circle
        cx={pos.x}
        cy={pos.y}
        r="1.22"
        fill="#fffdf3"
        stroke="#af9465"
        stroke-width=".58"
        opacity={1 - 0.82 * gold}
      />
    {/each}
  {/each}
{/snippet}

{#snippet flake(i: number)}
  <path
    d={i % 2
      ? "M-5 1 Q-2 -2 1 -3 Q3 -4 6 -3 Q4 -2 4 0 Q1 3 -3 3Z"
      : "M-5 2 Q-6 -1 -2 -3 L4 -3 Q1 -1 2 1 Q3 2 4 2 Q0 5 -5 2Z"}
    fill="#ffe58b"
    stroke="#bd9b51"
    stroke-width="1.15"
  />
  <path d="M-3 1 q2 -2 5 -3" fill="none" stroke="#fff4bc" stroke-width="1.1" />
{/snippet}

{#snippet flakes(gold: number)}
  {#each chips as chip, i (chip)}
    <g transform="translate({chip.x} {chip.y - 1}) rotate({chip.a})">
      {#if gold < 1}<g
          opacity={1 - gold}
          transform="scale({1 + 0.65 * gold} {1 - 0.56 * gold})"
          >{@render flake(i)}</g
        >{/if}
      {#if gold > 0}<path
          d="M-5 0 q4 -3 9 -1"
          stroke="#f3d183"
          stroke-width="2.2"
          opacity={gold * 0.75}
          fill="none"
        />{/if}
    </g>
  {/each}
{/snippet}

{#snippet portionSide()}
  <!-- The thin rounds form pale, slightly uneven strata below the browned surface. -->
  <path
    d="M0 -1 L43.5 28.4 Q69 23 84 11 L84 23 Q68 36 43.5 40 L0 11Z"
    fill="#e6c890"
    stroke="#a98451"
    stroke-width="1.45"
  />
  <path
    d="M0 2 q9 5 17 10 l12 6 14 9 M1 7 l8 4 14 9 10 5 9 5"
    fill="none"
    stroke="#fff0c1"
    stroke-width="2.6"
  />
  <path
    d="M44 32 q24 -5 39 -17 M45 36 q18 -4 33 -13"
    fill="none"
    stroke="#f5dda4"
    stroke-width="2.1"
  />
{/snippet}
