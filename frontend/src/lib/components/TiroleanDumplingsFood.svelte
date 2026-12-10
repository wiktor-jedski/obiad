<svelte:options namespace="svg" />

<script module lang="ts">
  import { sites } from "./MejadraKitchen.svelte";
  import { mix } from "./ZucchiniKitchen.svelte";
  import { die, flake } from "./PastaCasseroleWithHamFood.svelte";
  export { breadCube, fillingBit, dumpling, dough, butterPool };
  export const cubes = sites(24).sort((a, b) => a.y - b.y);
  export const filling = sites(52)
    .map(
      (s) =>
        ({
          ...s,
          kind: s.i % 4 === 0 ? "ham" : s.i % 4 === 1 ? "parsley" : "shallot",
        }) as const,
    )
    .sort((a, b) => a.y - b.y);
  export const portions = [
    { size: 0.85, px: -40, py: -5, wx: -38, wy: -1 },
    { size: 0.85, px: 7, py: -12, wx: 1, wy: -7 },
    { size: 0.85, px: 39, py: -3, wx: 38, wy: 0 },
    { size: 0.85, px: -9, py: 4, wx: -9, wy: 7 },
  ];
  export const breadY = (x: number, y: number) =>
    11 * y - 8 * (1 - x * x - y * y) - 2;
  const crumbs = sites(36);
  const butterSpecks = sites(24);
</script>

{#snippet breadCube(i: number, wet = 0)}
  <g
    stroke="#a3845a"
    stroke-width=".86"
    transform="scale({1 + 0.07 * wet} {1 - 0.12 * wet})"
  >
    <path
      d="M-7 -2.2 -3.1 -6 6.7 -5.3 6.6 1.8 2.4 5.7 -6.6 4.7Z"
      fill={`hsl(35 54% ${77 - 10 * wet}%)`}
    />
    <path
      d="M2.4 -1.6 6.7 -5.3 6.6 1.8 2.4 5.7Z"
      fill={i % 3 === 0 ? "#bf9057" : "#dbc090"}
    />
    <path
      d="M-7 -2.2 -3.1 -6 6.7 -5.3 2.4 -1.6Z"
      fill={`hsl(42 80% ${91 - 13 * wet}%)`}
    />
    <path
      d="m-4.1 .2 1.6 .1 m3.4 2.9 .7 .1 m-3.2 -7 1.7 .1"
      fill="none"
      stroke="#b3966b"
      stroke-width="1"
    />
    {#if wet > 0}<path
        d="m-2.7 -4.5 2.9 .2"
        fill="none"
        stroke="#fff1bb"
        opacity={wet}
      />{/if}
  </g>
{/snippet}

{#snippet fillingBit(kind: "shallot" | "ham" | "parsley", i: number, cook = 1)}
  {#if kind === "ham"}{@render die(i)}
    <path
      d="m-5.3 2.3 2.3 1 m5.8 -.7 2 -1.2"
      stroke="#aa6046"
      stroke-width="1.3"
      fill="none"
      opacity={cook}
    />
  {:else if kind === "parsley"}<g transform="scale(1.55)"
      >{@render flake(i, true)}</g
    >
  {:else}<g opacity={1 - 0.2 * cook} stroke-width=".85">
      <path
        d="M-4.6 -.8 -2.4 -3.6 3.8 -2.7 4.1 1.6 1.9 3.7 -4.2 2.7Z"
        fill={`rgb(${237 + 8 * cook} ${206 + 19 * cook} ${207 - 39 * cook})`}
        stroke={cook > 0.5 ? "#b09a72" : "#ad8791"}
      />
      <path
        d="M-3.9 -.6 1.4 .3 3.3 -2 M1.5 .4 l.2 2.3"
        fill="none"
        stroke={cook > 0.5 ? "#ddcda6" : "#cfa8b4"}
      />
    </g>{/if}
{/snippet}

<!-- Rough cut edges are worked into one smooth sphere; inclusions stay in the dough. -->
{#snippet dumpling(i: number, smooth = 1, cooked = 0)}
  {@const r = 1 - smooth}
  <g
    transform="rotate({i % 2 ? 7 : -5}) scale({1 + 0.07 * cooked})"
    stroke-width="1.35"
  >
    <path
      d="M{-17 - 2 * r} {1 - 3 * r} Q{-18 + 4 * r} {-12 - 5 * r} {-8 -
        3 * r} {-16 + 4 * r} Q{1 + 7 * r} {-21 - 2 * r} {10 - 2 * r} {-14 +
        5 * r} Q{19 + 5 * r} {-9 - 4 * r} {18 - 3 * r} {2 + 3 * r} Q{18 +
        4 * r} {14 - 4 * r} {8 - 2 * r} {16 + 2 * r} Q{-3 + 2 * r} {21 -
        5 * r} {-11 - 2 * r} {14 + 2 * r} Q{-18 + 4 * r} {10 + 4 * r} {-17 -
        2 * r} {1 - 3 * r}Z"
      fill={cooked ? "#ead9af" : "#e5cda0"}
      stroke="#9f8059"
    />
    <path
      d="M-14.8 5 Q-11 13 -2 14.3 Q9 16.4 15 7.3 Q13.7 15.6 5 17 Q-8 20 -14.8 9Z"
      fill="#c3a576"
      stroke="none"
    />
    <path
      d="M-12 -6 q2 -6 8 -7"
      fill="none"
      stroke="#fff0c9"
      stroke-width="2.2"
    />
    <path
      d="m-7 -4 5 -2 2 3 -5 2Z m12 6 3 -1 1.9 3.6 -3.5 .8Z"
      fill="#cf8d7a"
      stroke="#ac7465"
      stroke-width=".6"
    />
    <path
      d="m2 -10 3 .6 -.9 2.1 -3 -.4Z m-13 12 3.7 -1.3 1.2 1.7 -3.5 1.4Z m9 7 3 .5 -1 1.5 -2.9 -.3Z"
      fill="#718452"
      stroke="none"
    />
    <path
      d="m-5 5 2.3 -.5 m12 -10 1.2 1.2 m-18 2 1.2 .2"
      stroke="#c6a579"
      fill="none"
      stroke-width="1.6"
    />
  </g>
{/snippet}

{#snippet dough(smooth: number)}
  {@const r = 1 - smooth}
  <path
    d="M-61 1 Q-63 {-7 - 4 * r} -50 {-10 + 3 * r} Q-42 {-17 - 6 * r} -31 {-16 +
      2 * r} Q-18 {-23 - 6 * r} -7 {-20 + 3 * r} Q3 {-23 - 4 * r} 11 {-20 +
      2 * r} Q21 {-22 - 6 * r} 32 {-16 + 2 * r} Q45 {-17 -
      4 * r} 52 -9 Q64 -7 61 2 Q59 10 34 12 Q0 18 -34 12 Q-56 9 -61 1Z"
    fill="#e2c99e"
    stroke="#aa8c66"
    stroke-width="1.5"
  />
  {#each crumbs as s (s.i)}
    <g
      transform="translate({54 * s.x} {13 * s.y -
        5}) rotate({s.angle}) scale({s.i % 3 === 0 ? 0.37 : 0.55})"
    >
      {#if s.i % 3 === 0}{@render fillingBit(
          "ham",
          s.i,
        )}{:else if s.i % 3 === 1}{@render fillingBit(
          "parsley",
          s.i,
        )}{:else}<path
          d="M-5 1 l2 -4 7 1 -1 3Z"
          fill="#f5e7c7"
          stroke="#bfa37b"
          stroke-width=".85"
        />{/if}
    </g>
  {/each}
  <path
    d="M-44 -8 q8 -5 16 -5 m22 -4 q8 -1 15 .5"
    stroke="#f7e6bd"
    fill="none"
    stroke-width="2"
    opacity={0.35 + 0.6 * smooth}
  />
{/snippet}

{#snippet butterPool(amount: number, brown: number)}
  {#if amount > 0}<g transform="scale({Math.sqrt(amount)})">
      <path
        d="M-79 0 Q-76 -12 -51 -15 Q-33 -23 -6 -21 Q17 -24 42 -18 Q67 -17 77 -7 Q87 1 71 10 Q51 22 17 20 Q-12 26 -41 18 Q-70 16 -79 6Z"
        fill={`rgb(${mix(241, 164, brown)} ${mix(199, 99, brown)} ${mix(89, 43, brown)})`}
        stroke={brown > 0.5 ? "#925b32" : "#c6a04b"}
        stroke-width="1.1"
      />
      <path
        d="M-65 -3 q8 -6 21 -7 m58 25 q24 -1 34 -7"
        fill="none"
        stroke="#ffdf91"
        stroke-width="2"
        opacity={0.8 - 0.2 * brown}
      />
      {#each butterSpecks as s (s.i)}
        <ellipse
          cx={72 * s.x}
          cy={18 * s.y}
          rx={1 + (s.i % 3) * 0.42}
          ry=".97"
          fill="#774526"
          opacity={brown}
        />
      {/each}
    </g>{/if}
{/snippet}
