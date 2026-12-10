<svelte:options namespace="svg" />

<script module lang="ts">
  import { chickenStrip } from "./AjiFood.svelte";
  import { fillingBit } from "./TiroleanDumplingsFood.svelte";
  import { mushroomFace } from "./MushroomCroquetteFood.svelte";
  import { bacon } from "./ChickenGratinFood.svelte";
  import { garnish } from "./PotatoSaladFood.svelte";
  import { sites } from "./MejadraKitchen.svelte";
  export { shred, shallot, dressing, scoop, topping, dish };
  const fibres = sites(10).sort((a, b) => a.y - b.y);
  export const portions = [
    [-40, -2, -7],
    [3, -5, 3],
    [40, 0, 9],
    [-14, 6, -3],
    [17, 7, 5],
  ];
  export const garnishes = [
    [-42, 2, -13],
    [1, 2, -16],
    [39, -1, -10],
    [-24, -5, -26],
    [24, -4, 9],
    [-9, 7, 18],
    [45, 3, -14],
    [-35, -7, -13],
    [-19, 7, 18],
    [5, -7, -11],
    [28, 7, 24],
    [47, -3, -5],
  ];
</script>

{#snippet shred(coat: number)}
  {@render chickenStrip()}
  {#if coat > 0}<g opacity={coat}>
      <path
        d="M-15 2l6 -5l8 -1l9 -4l-3 3l11 -2l-7 6l-12 3l-7 4l2 -3l-10 3Z"
        fill="#f0dca3"
        stroke="#b59d73"
        stroke-width="1.05"
      />
      <path
        d="M-10 3q7 -.8 15 -5.3 M-1 1l8 -2.6"
        fill="none"
        stroke="#fff3d4"
        stroke-width="1.3"
      />
    </g>{/if}
{/snippet}
{#snippet shallot(i: number)}<g transform="scale(.7)"
    >{@render fillingBit("shallot", i, 0)}</g
  >{/snippet}
{#snippet dressing()}
  <ellipse
    rx="63"
    ry="13.6"
    fill="#e9d39a"
    stroke="#c2aa7c"
    stroke-width="1.2"
  />
  <path
    d="M-56 -2q10 -4 23 -4 M20 7q16 -.2 27 -3 M-6 -5q8 -1.5 16 -.5"
    stroke="#fff0c9"
    stroke-width="1.7"
    fill="none"
  />
{/snippet}
{#snippet scoop()}
  <path
    d="M-28 2q-3 -5 5 -7q2 -4 10 -3q5 -5 14 -3q9 -3 13 1q8 -2 12 3q7 1 5 7q-2 5 -11 6q-8 5 -17 2q-12 4 -19 -1q-9 1 -12 -5Z"
    fill="#ecdbac"
    stroke="#bda57e"
    stroke-width="1.25"
  />
  {#each fibres as s (s.i)}<g
      transform="translate({21 * s.x} {6.2 * s.y - 1}) rotate({s.angle *
        0.69}) scale(.61)">{@render shred(1)}</g
    >
    {#if s.i % 3 === 0}<g
        transform="translate({s.x * 17 + 2} {s.y * 6 +
          2}) rotate({s.angle}) scale(.65)">{@render shallot(s.i)}</g
      >{/if}
  {/each}
{/snippet}
{#snippet topping(i: number)}
  {#if i < 3}<g transform="scale(.66 .86)">{@render bacon(1)}</g>
  {:else if i < 7}<g transform="scale(.84 .75)">{@render mushroomFace(1)}</g>
  {:else}<g transform="rotate({i * 39}) scale(1.03)">
      {@render garnish(1)}
      <g transform="translate(5 -4) rotate(54) scale(.73)"
        >{@render garnish(1)}</g
      >
    </g>{/if}
{/snippet}
{#snippet dish()}
  <path
    d="M-86 -1Q-82 24 -57 34Q0 52 57 34Q82 22 86 -1Z"
    fill="#86a9ac"
    stroke="#536e73"
  />
  <path
    d="M-70 13q10 12 31 16 M23 32q22 -2 38 -10"
    fill="none"
    stroke="#d5ded2"
    stroke-width="2.7"
  />
  <ellipse rx="86" ry="22" fill="#e9ede0" stroke="#667c7b" />
  <ellipse
    rx="78"
    ry="17.5"
    fill="#cdd9cd"
    stroke="#a1b6ad"
    stroke-width="1.3"
  />
{/snippet}
