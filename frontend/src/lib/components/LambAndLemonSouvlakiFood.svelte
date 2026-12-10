<svelte:options namespace="svg" />

<script module lang="ts">
  import { bowl } from "./ZucchiniKitchen.svelte";
  import { cube } from "./BeefStewFood.svelte";
  import { sites } from "./MejadraKitchen.svelte";
  import { ramekin } from "./FennelDauphinoiseFood.svelte";
  export { dressing, reservedDish, lamb, lambBowl, stick, kebab, minced };
  export const gold = "#c9b455";
  export const chunks = [-42, -14, 14, 42, -42, -14, 14, 42].map((x, i) => ({
    i,
    x,
    y: i < 4 ? -7 : 5,
    angle: [-8, 6, -5, 9, 6, -6, 9, -7][i],
    size: i === 6 ? 0.9 : 0.78,
  }));
  export const slots = [-47, -16, 16, 47];
  const flecks = sites(30);
</script>

{#snippet minced(i: number, herb: boolean)}
  {#if herb}<path
      d={i % 2
        ? "M-2 -.8 l2.2 1.5 2.1 -.7 m-2.1 .7 .8 1.6"
        : "M-2 .8 l3.6 -1.6"}
      fill="none"
      stroke={i % 3 ? "#4f8048" : "#748c44"}
      stroke-width="1.6"
    />
  {:else}<path
      d={i % 2
        ? "M-2.6 -.9 l2.3 -1.3 2.3 1.3 -.5 2.6 -3.1 .1Z"
        : "M-2.2 -1.6 l3.2 -.3 1.4 2.2 -1.9 1.4 -3.2 -.8Z"}
      fill="#f1e0b3"
      stroke="#b69970"
      stroke-width=".8"
    />{/if}
{/snippet}

{#snippet dressing(amount: number, herby = 1)}
  {#if amount > 0}<g
      transform="translate(0 {5 * (1 - amount)}) scale({Math.sqrt(
        amount,
      )} {Math.sqrt(amount)})"
    >
      <ellipse
        rx="63.8"
        ry="13.7"
        fill={gold}
        stroke="#aa9544"
        stroke-width=".8"
      />
      <path
        d="M-55 -.7q8 -5.5 18 -5.8m45 17q16 -.4 28 -3.3"
        fill="none"
        stroke="#f2dc8d"
        stroke-width="1.7"
      />
      <g opacity={herby}
        >{#each flecks as f (f.i)}<path
            d={f.i % 3 ? "M-1.6 0l2 .7 1.3 -.7" : "M-2 0q1 -1.5 3.8 -.5"}
            transform="translate({57 * f.x} {11 * f.y}) rotate({f.angle})"
            stroke={f.i % 3 ? "#557348" : "#f6de79"}
            stroke-width="1.35"
            fill="none"
          />{/each}</g
      >
    </g>{/if}
{/snippet}

{#snippet reservedDish(amount: number)}
  {@render ramekin(0, 0, 0)}
  <g transform="scale(.70 1.16)">{@render dressing(amount)}</g>
{/snippet}

{#snippet lamb(i: number, coat: number, cooked = 0, marks = 0)}
  <g transform="rotate({chunks[i].angle})">
    {@render cube(cooked)}
    <g opacity={coat}>
      <path
        d="M-12 -4l10 -5 11 2 -7 2 -6 .3 -5 3Z"
        fill="#e6c96c"
        fill-opacity={0.51 - 0.25 * cooked}
        stroke="none"
      />
      <path
        d="M-9 -4l4 -1.8m6 -.8 3 -.5m3 9 2.6 -1.2"
        stroke="#ffe0a2"
        fill="none"
        stroke-width="1.5"
      />
      <path
        d="m-5 -2 1.7 -.8m4 -4 1.9 .1m5 17 2 -.6"
        fill="none"
        stroke="#557344"
        stroke-width="1.65"
      />
    </g>
    <g opacity={marks} fill="none" stroke-linecap="round">
      <path
        d="m-11 -3 9 -5m-2 8 11 -7m-1 6 6 -4"
        stroke="#5d392b"
        stroke-width="2.7"
      />
      <path
        d="m-10 -2.6 4 -2m2.8 4 4.2 -2.7"
        stroke="#805538"
        stroke-width="1"
      />
    </g>
  </g>
{/snippet}

{#snippet lambBowl()}
  {@render bowl()}{@render dressing(1)}
  {#each chunks as c (c.i)}<g
      transform="translate({c.x} {c.y}) scale({c.size} {c.size * 0.88})"
      >{@render lamb(c.i, 1)}</g
    >{/each}
{/snippet}

{#snippet stick(offset = 0)}
  <g transform="translate({offset} 0)">
    <path
      d="M-79 0l8 -2 152 -.4q3 .2 3 2t-3 2l-152 -.4Z"
      fill="#d5b579"
      stroke="#8d6a41"
      stroke-width="1.1"
    />
    <path d="M-65 -.3L78 -.8" stroke="#f2d89e" stroke-width=".8" />
  </g>
{/snippet}

{#snippet kebab(row: number, brown: number, char: number, turn = 0, offset = 0)}
  {@render stick(offset)}
  {#each slots as x, j (x)}
    {@const s = chunks[row * 4 + j]}
    <g
      transform="translate({x} {-2 * Math.sin(turn)}) scale({s.size *
        1.17} {s.size * (1 - 0.38 * Math.abs(Math.sin(turn)))}) skewX({10 *
        Math.sin(turn)})"
    >
      {@render lamb(s.i, 1, brown, char)}
    </g>
  {/each}
{/snippet}
