<svelte:options namespace="svg" />

<script module lang="ts">
  import PaellaCatch from "./PaellaCatch.svelte";
  import { prawn } from "./KungPoPrawnsFood.svelte";
  import { codBite } from "./PortugueseFishStewCaldeiradaDePeixeFood.svelte";
  import { potatoCube } from "./PaprikaCreamPorkStewFood.svelte";
  import { sites } from "./MejadraKitchen.svelte";
  import { mix, ease } from "./ZucchiniKitchen.svelte";
  import { cover } from "./ChickenCouscousTools.svelte";
  import { measuringCup } from "./CarbonaraFood.svelte";
  import { bay } from "./OssobucoFood.svelte";
  export {
    shell,
    head,
    peeledPrawn,
    spice,
    aromatic,
    mainBite,
    checkedBite,
    thymeLeaf,
    sauce,
    rouille,
    fennel,
    lid,
    stockJug,
    pourJug,
  };
  export const veg = sites(46),
    pulp = sites(24),
    leaves = sites(17);
  export const spicePlaces = [
    [96, 122],
    [155, 108],
    [198, 126],
  ];
  export const portions = [
    { kind: "potato", x: 85, y: 113 },
    { kind: "potato", x: 147, y: 104 },
    { kind: "potato", x: 180, y: 134 },
    { kind: "potato", x: 150, y: 132 },
    { kind: "fish", x: 120, y: 113 },
    { kind: "fish", x: 204, y: 122 },
    { kind: "fish", x: 109, y: 136 },
    { kind: "prawn", x: 173, y: 108 },
    { kind: "prawn", x: 153, y: 120 },
    { kind: "prawn", x: 81, y: 127 },
  ] as const;
  export const mussels = [
    [97, 106, -20],
    [137, 112, 16],
    [185, 117, -14],
    [130, 138, 12],
    [176, 132, -9],
  ];
  export const stockColor = "#dbac69",
    red = "#ad472c",
    orange = "#e7a26b";
</script>

{#snippet head(cook: number)}
  <g
    style:filter={`grayscale(${0.94 * (1 - cook)}) saturate(${1 + 1.6 * cook})`}
    ><PaellaCatch kind="head" /></g
  >
  <path
    d="M-7 -4q6 -7 15 -2L6 2Q-1 1 -7 -4Z"
    fill="#e97950"
    stroke="none"
    opacity={cook}
  />
  <path
    d="m1 -6 5 1 m-5 5 4 1"
    stroke="#d5a155"
    stroke-width="2.4"
    opacity={cook}
  />
{/snippet}
{#snippet shell(cook: number)}
  <g
    stroke={`rgb(${mix(95, 164, cook)} ${mix(123, 77, cook)} ${mix(124, 58, cook)})`}
    stroke-width="1.3"
  >
    <path
      d="M-21 -10Q-9 -19 5 -13Q19 -10 23 5L19 9Q13 -2 6 -4Q-4 -9 -20 1Z"
      fill={`rgb(${mix(160, 228, cook)} ${mix(184, 123, cook)} ${mix(179, 102, cook)})`}
    />
    <path
      d="M-16 -12q5 3 4 10m5 -13q6 4 5 10 m5 -8q6 3 5 10 m4 -6q5 4 4 9 M-20 1q-2 8 -8 10m14 -13q-2 8 -9 12m15 -14q-1 8 -8 13m15 -15q0 8 -7 13"
      fill="none"
    />
    <path d="M-18 -9l4 -2 M3 -10l4 2" stroke="#ede3c1" fill="none" /><path
      d="M-11 -10l4 -2 M10 -4l3 2"
      stroke="#e9b05e"
      stroke-width="3"
      opacity={cook}
    />
  </g>
{/snippet}
{#snippet peeledPrawn(cook: number)}
  {@render prawn(0.06, cook)}
  <path
    d="M-25 3Q-28 -2 -24 -7Q-15 -15 -3 -14Q11 -15 20 -2Q25 6 19 13L16 11Q19 5 13 1Q6 -4 -2 -1Q-15 4 -25 3Z"
    fill={`color-mix(in srgb,#c3d1ce,#f3aa89 ${100 * cook}%)`}
    stroke="none"
  />
  <path
    d="M-23 -4q5 -5 12 -6m4 -1q6 0 10 3"
    fill="none"
    stroke="#edf0df"
    stroke-width="1.8"
  />
{/snippet}
{#snippet lid(lift: number, fog: number)}
  {#if lift < 1}<g
      transform="translate({146 + 25 * lift} {120 - 68 * lift}) rotate({7 *
        lift}) scale({1 - 0.26 * lift}) translate(-146 -120)"
      opacity={1 - ease(lift, 0.66, 1)}>{@render cover(0, fog)}</g
    >{/if}
{/snippet}
{#snippet stockJug(level: number, color: string)}
  <g class="metric">{@render measuringCup(level, color)}</g>
  <path
    d="M8 -11.4h10 M12 -3.8h6 M8 3.8h10 M12 11.4h5"
    stroke="#506968"
    stroke-width="1.5"
  />
  <g
    font-family="sans-serif"
    font-size="7"
    font-weight="bold"
    fill="#384e50"
    stroke="none"
    ><text x="-14" y="-9">200</text><text x="-14" y="6">100</text></g
  >
{/snippet}
{#snippet pourJug(
  t: number,
  x: number,
  y: number,
  color: string,
  level: number,
)}
  {@const tilt = ease(t, 0.06, 0.27) - ease(t, 0.72, 0.91)}
  {@const out = ease(t, 0.8, 1)}
  {@const front = ease(t, 0.24, 0.35)}
  {@const tail = ease(t, 0.7, 0.79)}
  {#if t < 1}
    <g
      transform="translate({x + 32 * out} {y - 12 * out}) rotate({-57 *
        tilt}) translate(27 25)"
      opacity={1 - out}
      >{@render stockJug(level * (1 - ease(t, 0.24, 0.72)), color)}</g
    >
    {#if front > tail}<path
        d="M{x} {y}Q{x - 4} {y + 13} {x - 6} 118"
        pathLength="1"
        stroke-dasharray="{front - tail} 2"
        stroke-dashoffset={-tail}
        stroke={color}
        fill="none"
        stroke-width="5.5"
      />{/if}
  {/if}
{/snippet}
{#snippet fennel()}
  <g fill="#89a75f" stroke="#698850" stroke-width="1.5"
    ><path
      d="M-11 -9L-19 -37l6 -3 13 30M-3 -13l1 -38 6 1 4 39M7 -13l12 -28 6 3 -12 32"
    />
    <path
      d="M-15 -37l-7 -8m7 6 -3 -12m17 4 -4 -9m5 7 6 -9m15 19 8 -7m-6 4 2 -10"
      fill="none"
    /></g
  >
  <path
    d="M-17 18Q-32 11 -28 -3Q-24 -15 -15 -22L-13 -32Q-8 -24 -4 -23L0 -35Q2 -24 7 -22L19 -29L15 -20Q31 -10 26 6Q22 21 5 22L2 25 -4 23Q-10 24 -17 18Z"
    fill="#e1e9be"
    stroke="#8c9c6e"
  />
  <path
    d="M-15 -19Q-26 5 -9 17M-9 -23Q-17 2 -3 18M1 -23Q-7 7 3 18M11 -19Q19 3 7 18"
    fill="none"
    stroke="#b6c798"
    stroke-width="2.1"
  />
{/snippet}
{#snippet aromatic(i: number, soft: number, gold: number)}
  {@const colors =
    i % 3 === 0
      ? ["#c4d99e", "#dec084"]
      : i % 3 === 1
        ? ["#eee3bb", "#d8b274"]
        : ["#f5e5bb", "#e1b979"]}
  <g transform="scale({1 - 0.1 * soft} {1 - 0.3 * soft})" stroke-width=".9">
    <path
      d={i % 3 === 2
        ? "M-3.1 -1l2.4 -1.8 3.7 1.4 -.8 2.8 -4 .6Z"
        : "M-4 -2l4 -2.2 4.7 1.8 .2 4.4 -4.5 2.1 -4.4 -2.1Z"}
      fill={`color-mix(in srgb,${colors[0]},${colors[1]} ${100 * gold}%)`}
      stroke="#a49768"
    />
    {#if i % 3 !== 2}<path
        d="M-3 -1.7L.4 -.2l3.3 -1.6M.4 -.2v3"
        fill="none"
        stroke="#bdaf82"
      />{/if}
  </g>
{/snippet}
{#snippet spice(i: number)}
  {#if i === 0}<path
      d="M-17 -2Q-12 -11 -3 -5Q4 2 11 -4Q15 -7 17 -4Q12 6 4 5Q-4 5 -9 -1Q-14 -4 -17 2Z"
      fill="#f1a13e"
      stroke="#c57b32"
      stroke-width="1.3"
    /><path d="M-10 -4Q-5 -3 1 1 T12 0" fill="none" stroke="#ffe2a1" />
  {:else if i === 1}<g fill="#915a36" stroke="#6e422b" stroke-width=".9"
      >{#each [0, 45, 90, 135, 180, 225, 270, 315] as a (a)}<g
          transform="rotate({a})"
          ><path d="M-1 1Q-5 -4 0 -12Q6 -4 2 1Z" /><ellipse
            cy="-5.3"
            rx="1.2"
            ry="3"
            fill="#bf8251"
          /></g
        >{/each}</g
    >
  {:else}{@render bay()}{/if}
{/snippet}
{#snippet sauce(t: number)}
  <ellipse
    cx="146"
    cy="120"
    rx={93 - 2 * t}
    ry={28 - 1.6 * t}
    fill={`color-mix(in srgb,#c86a45,${red} ${t * 100}%)`}
    stroke="#99462d"
    stroke-width="1.3"
  />
  {#each pulp as b (b.i)}<path
      d="M-4 0q1 -3 4 -2l4 .5q2 2 -1 3l-5 .4Z"
      transform="translate({146 + 83 * b.x} {120 + 23 * b.y}) rotate({b.angle *
        0.5}) scale({0.73 + 0.22 * (b.i % 3)})"
      fill={b.i % 4 ? "#d97a4e" : "#dfaa70"}
      stroke="none"
    />{/each}
{/snippet}
{#snippet mainBite(i: number, cook: number)}
  {#if portions[i].kind === "potato"}<g transform="scale(.60 .58)"
      >{@render potatoCube(1)}</g
    >
  {:else if portions[i].kind === "fish"}{@render codBite(i, cook)}
  {:else}<g transform="scale(.54) rotate({10 * (i - 8)})"
      >{@render peeledPrawn(cook)}</g
    >{/if}
{/snippet}
{#snippet checkedBite(i: number, id: string, split: number, inspect = 0)}
  {#if i === 5 && split > 0}
    <clipPath id="{id}-loin"><path d="M-24 -20 H10 L-8 20 H-24Z" /></clipPath>
    <clipPath id="{id}-flake"><path d="M10 -20H25V20H-8Z" /></clipPath>
    <g clip-path="url(#{id}-loin)">{@render mainBite(i, 1)}</g>
    <g transform="translate({8 * split} {-3 * split})"
      ><g clip-path="url(#{id}-flake)">{@render mainBite(i, 1)}</g></g
    >
  {:else if i === 9 && split > 0}
    <g transform="scale(.54) rotate(10)">
      {#each [-1, 1] as side (side)}
        <clipPath id="{id}-cut-{side}"
          ><rect
            x={side === -1 ? -34 : -8}
            y="-24"
            width={side === -1 ? 26 : 44}
            height="52"
          /></clipPath
        >
        <g
          transform="translate({side * split * (3.5 + 3 * inspect)} {side *
            split})"
        >
          <g clip-path="url(#{id}-cut-{side})">{@render peeledPrawn(1)}</g>
          <path
            d="M-8 -14 q{side * 5 * split} 6 0 17 q{-side *
              3 *
              split} -5 0 -17Z"
            fill="#ffd7c3"
            stroke="#c98672"
            stroke-width={split}
          />
        </g>
      {/each}
    </g>
  {:else}{@render mainBite(i, 1)}{/if}
{/snippet}
{#snippet thymeLeaf(i: number)}<g transform="rotate({i * 47})"
    ><path
      d="M-4 1Q-2 -3 3 -2Q4 .8 -1 2Z"
      fill={i % 3 ? "#718a4b" : "#477747"}
      stroke="#47643b"
      stroke-width=".7"
    /></g
  >{/snippet}
{#snippet rouille()}
  <path
    d="M-15 2Q-17 -3 -10 -5Q-6 -5 -5 -8Q-1 -12 4 -8Q9 -5 14 -4Q20 1 12 4Q1 8 -11 5Z"
    fill={orange}
    stroke="#bb754f"
    stroke-width="1.1"
  />
  <path
    d="M-9 -.5Q-3 -1 -2 -5Q0 -7 3 -5"
    fill="none"
    stroke="#ffd4a2"
    stroke-width="1.8"
  />
{/snippet}

<style>
  .metric :global(text),
  .metric :global(path[stroke="#506968"]) {
    display: none;
  }
</style>
