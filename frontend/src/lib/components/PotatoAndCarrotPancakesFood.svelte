<svelte:options namespace="svg" />

<script module lang="ts">
  import { potato } from "./PierogiFood.svelte";
  import { carrot, carrotOutline } from "./BeefStewFood.svelte";
  import { sites } from "./MejadraKitchen.svelte";
  import { mix } from "./ZucchiniKitchen.svelte";
  import { ring } from "./PorkGyozaFood.svelte";

  export { root, ribbon, patty, cream };
  export const roots = [
    { x: 83, y: 103, size: 0.73, half: 36, a: -10 },
    { x: 151, y: 101, size: 0.76, half: 36, a: 9 },
    { x: 115, y: 146, size: 0.8, half: 36, a: -5 },
    { x: 212, y: 119, size: 0.78, half: 60, a: -8 },
    { x: 214, y: 148, size: 0.78, half: 60, a: -7 },
  ];
  const disk = sites(64);
  export const ribbons = disk.map((_, i) => ({
    ...disk[(i * 29) % 64],
    i,
    source: i < 48 ? Math.floor(i / 16) : 3 + Math.floor((i - 48) / 8),
    pass: i < 48 ? (i % 16) / 16 : (i % 8) / 8,
  }));
  const flecks = sites(19);
  const outline =
    "M-25 -2 l3 -4 4 .3 2 -3.4 4 1.1 Q-6 -13 -1 -10 l5 -2 4 2.2 4 -1 3 2.4 5 -.3 2.5 3.8 4 1.3 -.5 3.7 2.2 2.4 -4 2.4 -2.3 3.3 -5.8 -.1 -3.1 2.5 -4.9 -1.3 -4.7 2.5 -4.8 -1.5 -4.3 1 -3.3 -2.4 -5.3 -.1 -2.1 -3.1 -4.7 -1.2 1.1 -3.1 -2.6 -2.3Z";
</script>

{#snippet root(i: number, skin = false)}
  {#if i < 3}
    {@render potato(skin)}
  {:else}
    <g transform="scale(.84) translate(-70 0)">
      {@render carrot()}
      {#if skin}
        <path
          d={carrotOutline}
          fill="#cd793a"
          stroke="#9b653b"
          stroke-width="1.7"
        />
        <path
          d="M103 -10 q4 3 2 6 m10 7 3 4 M69 -5 l1 4 m-24 -2 2 3 m39 2 2 4 m31 -17 1 4"
          fill="none"
          stroke="#ad6337"
        />
        <ellipse
          cx="132"
          rx="5.6"
          ry="12.3"
          fill="#d68b49"
          stroke="#a16c3d"
          stroke-width="1.3"
        />
        <ellipse cx="133" rx="1.7" ry="5" fill="#aa7948" stroke="none" />
      {/if}
    </g>
  {/if}
{/snippet}

{#snippet ribbon(i: number)}
  <path
    d="M-7 1 Q-3 -2 0 -.3 T8 -2"
    fill="none"
    stroke={i < 48 ? "#bb994f" : "#c56731"}
    stroke-width="3.6"
  />
  <path
    d="M-7 .5 Q-3 -2.5 0 -.8 T8 -2.5"
    fill="none"
    stroke={i < 48
      ? i % 3
        ? "#f5dc9a"
        : "#ffe9b7"
      : i % 3
        ? "#f39448"
        : "#ffae62"}
    stroke-width="2.3"
  />
{/snippet}

{#snippet patty(flat: number, gold = 0, rim = gold)}
  <g
    transform="scale({mix(0.65, 1, flat)} {mix(1.02, 0.91, flat)})"
    stroke-width="1.5"
  >
    <path
      d={outline}
      transform="translate(0 {mix(5.5, 2.5, flat)})"
      fill={`hsl(${43 - 13 * rim} 51% ${60 - 28 * rim}%)`}
      stroke="#916538"
    />
    <path
      d={outline}
      fill={`hsl(${46 - 10 * gold} ${67 + 7 * gold}% ${74 - 18 * gold}%)`}
      stroke={gold > 0.5 ? "#a06930" : "#b99b62"}
    />
    {#each flecks as f (f.i)}
      <g transform="translate({21 * f.x} {8.5 * f.y}) rotate({f.angle})">
        {#if f.i % 5 === 1}
          <g transform="scale(.68)">{@render ring(f.i)}</g>
        {:else}
          <path
            d="M-4 1 q2 -2 4 -1.4 t3.6 -1.2"
            fill="none"
            stroke={f.i % 3 === 0 ? "#de762d" : "#ffe5a0"}
            stroke-width="2.2"
          />
        {/if}
        {#if f.i % 3 !== 2}<path
            d="M-4 -1 q3 -2 6 -1 l1.8 1.3 q-2 .4 -4 1.4Z"
            opacity={gold * 0.91}
            fill={f.i % 2 ? "#a7682d" : "#b67a31"}
            stroke="none"
          />{/if}
      </g>
    {/each}
  </g>
{/snippet}

{#snippet cream()}
  <path
    d="M-12 2 Q-13 -2 -7 -4 Q-3 -5 1 -10 Q2 -6 6 -6 Q14 -5 13 1 Q15 5 7 6 Q-2 9 -10 6Z"
    fill="#fff8e9"
    stroke="#c5b99d"
    stroke-width="1.3"
  />
  <path
    d="M-8 2 q3 -3 8 -3 t5 -2"
    fill="none"
    stroke="#e3d8bd"
    stroke-width="1.4"
  />
{/snippet}
