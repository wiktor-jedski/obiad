<svelte:options namespace="svg" />

<script module lang="ts">
  import { sites } from "./MejadraKitchen.svelte";
  import { ease, mix } from "./ZucchiniKitchen.svelte";
  export const eggMix = "#edce81",
    batterColor = "#edc485";
  const carrotBits = sites(44),
    zestBits = sites(11);
  export const shreds = [
    ...carrotBits.map((s) => ({ ...s, zest: false })),
    ...zestBits.map((s) => ({ ...s, i: s.i + carrotBits.length, zest: true })),
  ];
  const crumbs = sites(26);
  const pores = [
    [-17, -2],
    [-7, -7],
    [6, -4],
    [15, 2],
    [-6, 5],
    [4, 6],
  ];
  export { shred, scattered, mound, cake };
</script>

{#snippet shred(i: number)}
  {#if shreds[i].zest}
    <path
      d="M-2 1 q1 -2 2 -1 t2 -1"
      fill="none"
      stroke={i % 2 ? "#82963c" : "#9aae46"}
      stroke-width="1.7"
    />
  {:else}
    <path
      d="M-4.1 .9 q1.8 -1.7 3.8 -.8 t4.1 -1.2"
      fill="none"
      stroke={["#da7934", "#ee9242", "#cc6b2f"][i % 3]}
      stroke-width="2.1"
    />
  {/if}
{/snippet}

{#snippet scattered(angle = 0, embedded = 0)}
  {#each shreds as s (s.i)}
    {@const a = angle * (1 + (s.i % 3) * 0.06)}
    <g
      transform="translate({54 * (s.x * Math.cos(a) - s.y * Math.sin(a))} {10 *
        (s.x * Math.sin(a) + s.y * Math.cos(a))}) rotate({s.angle +
        angle * 14}) scale({1 - 0.18 * embedded})"
      opacity={1 - 0.27 * embedded}>{@render shred(s.i)}</g
    >
  {/each}
{/snippet}

{#snippet mound(amount = 1, color = "#f2e5ca", texture = false)}
  {#if amount > 0}
    <g transform="scale({Math.sqrt(amount)} {amount})">
      <path
        d="M-47 2 Q-42 -3 -32 -6 Q-21 -10 -10 -16 Q-1 -22 9 -17 Q22 -12 29 -6 Q41 -4 48 2 Q31 9 10 8 Q-22 12 -47 2Z"
        fill={color}
        stroke="#bbab8b"
        stroke-width="1.1"
      />
      {#each crumbs as s (s.i)}
        <rect
          x={s.x * 36}
          y={s.y * 6 - 7 * (1 - Math.abs(s.x))}
          width={texture ? 2.8 : 1.8}
          height={texture ? 2.1 : 1.05}
          rx=".4"
          fill={s.i % 3 ? "#fff7de" : "#cbbd9e"}
          stroke="none"
        />
      {/each}
    </g>
  {/if}
{/snippet}

{#snippet cake(i: number, bubbles: number, gold: number, rim = gold)}
  <g transform="rotate({[-5, 7, -4][i]})" stroke-width="1.3">
    <path
      d="M-27 -1 Q-26 -11 -7 -12 Q9 -15 23 -6 Q29 -3 27 3 Q25 13 3 14 Q-20 15 -26 7 Q-29 3 -27 -1Z"
      fill={`hsl(${37 - 7 * rim} 60% ${65 - 24 * rim}%)`}
      stroke="#a67445"
    />
    <path
      d="M-28 0 Q-29 -6 -20 -10 Q-10 -15 3 -13 Q16 -14 24 -7 Q33 -1 24 6 Q17 12 -2 12 Q-20 13 -26 6 Q-29 4 -28 0Z"
      fill={`hsl(${38 - 5 * gold} ${71 - 14 * gold}% ${74 - 21 * gold}%)`}
      stroke={gold > 0.5 ? "#966637" : "#bc975e"}
    />
    {#each crumbs as s (s.i)}
      <g transform="translate({23 * s.x} {9 * s.y - 1}) rotate({s.angle})">
        {#if s.i % 3 === 0 || s.i % 5 === 1}<path
            d="M-2.6 .7 q1.4 -1.4 3 -.8 l1.6 -.6"
            fill="none"
            stroke={s.i % 5 === 0 ? "#a8a15b" : "#da8239"}
            stroke-width="1.4"
          />{/if}
        <path
          d="M-2.5 0 q.8 -1.8 2.8 -1.3 l2 .7 q.4 1.1 -1.9 1.8 l-2.2 -.1Z"
          fill={s.i % 3 ? "#a76a31" : "#c88a44"}
          stroke="none"
          opacity={gold * (s.i % 2 ? 0.82 : 0.54)}
        />
      </g>
    {/each}
    {#each pores as pos, j (pos)}
      {@const height = ease(bubbles, 0.12 * j, 0.27 + 0.12 * j)}
      {@const popped =
        j % 3 === 1 ? 0 : ease(bubbles, 0.29 + 0.12 * j, 0.55 + 0.12 * j)}
      {#if height > 0 && gold < 0.5}
        <g
          transform="translate({i === 1
            ? -pos[0]
            : pos[0]} {pos[1]}) scale({height})"
        >
          <ellipse
            rx={3.5 + (j % 2) * 0.5}
            ry={mix(3.2, 2.1, popped)}
            fill="#f9de9d"
            stroke="#ae8148"
            stroke-width="1"
          />
          <ellipse
            cy=".2"
            rx={2.8 * popped}
            ry={1.6 * popped}
            fill="#9a683c"
            stroke="none"
          />
          <path
            d="M-2 -.7 q.6 -1.5 2.2 -1.4"
            fill="none"
            stroke="#fff4cc"
            stroke-width="1.25"
          />
        </g>
      {/if}
    {/each}
  </g>
{/snippet}
