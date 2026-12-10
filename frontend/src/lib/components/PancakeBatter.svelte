<svelte:options namespace="svg" />

<script module lang="ts">
  import BalloonWhisk from "./BalloonWhisk.svelte";
  import { bowl, spoon, part, mix, ease } from "./ZucchiniKitchen.svelte";
  import { oilBottle } from "./ChickenCouscousTools.svelte";
  import { measuringCup } from "./CarbonaraFood.svelte";
  /** Filled mixing bowl, measured pour and whisk shared by the pancake recipes. */
  export { batterBowl, cupPour, beat };
  const flour = "#e5c27b",
    batter = "#e8ca85";
  const clumps = [
    [-39, 2],
    [-25, -5],
    [-10, 4],
    [12, -5],
    [36, 1],
  ];
  const powderDishes = [
    { x: 52, to: 113, color: flour, size: 0.43, start: 0 },
    { x: 152, to: 148, color: "#f7f2de", size: 0.31, start: 0.19 },
    { x: 234, to: 173, color: "#fffaf0", size: 0.4, start: 0.37 },
  ];
</script>

<script lang="ts">
  let {
    mode,
    progress: t,
  }: { mode: "dry" | "water" | "oil" | "khmer"; progress: number } = $props();
  const water = $derived(ease(t, 0.14, 0.49));
  const oil = $derived(ease(t, 0.06, 0.22));
  const milk = $derived(ease(t, 0.085, 0.29));
  const khmerWater = $derived(ease(t, 0.39, 0.57));
  const onWhisk = $derived(
    mode === "dry"
      ? part(t, 0.63, 1)
      : mode === "khmer"
        ? part(t, 0.48, 1)
        : part(t, mode === "oil" ? 0.19 : 0.25, 1),
  );
</script>

{#snippet batterBowl(color: string, level = 1)}
  {@render bowl()}
  {#if level > 0}
    <ellipse
      cy={5 - 5 * level}
      rx={54 + 10 * level}
      ry={9 + 4 * level}
      fill={color}
      stroke="#aa8e5c"
      stroke-width="1"
    />
    <path
      d="M-48 1 q8 -5 19 -6 M26 6 q9 -.5 14 -3"
      fill="none"
      stroke="#fff0c7"
      stroke-width="1.7"
      opacity=".7"
    />
  {/if}
{/snippet}

{#snippet mound(x: number, y: number, size: number, color: string)}
  <g transform="translate({x} {y}) scale({size})">
    <path
      d="M-24 2 Q-19 -3 -12 -4 L-6 -9 Q0 -13 8 -8 L17 -4 Q24 -3 25 2 Q15 6 0 6 Q-21 6 -24 2Z"
      fill={color}
      stroke="#b6a384"
      stroke-width="1.2"
    />
    <path
      d="M-12 -2 l5 -2 m7 -2 l4 1 M8 1 l3 .3"
      fill="none"
      stroke="#ac976e"
      stroke-width="1"
    />
  </g>
{/snippet}

{#snippet beat(x: number, y: number, time: number, leave = true)}
  {@const down = ease(time, 0, 0.14) - (leave ? ease(time, 0.87, 1) : 0)}
  {@const a = Math.PI * 8 * time}
  {#if down > 0}
    <g
      transform="translate({x + 36 * Math.sin(a) * down + 37 * (1 - down)} {y +
        6 * Math.cos(a) * down -
        48 * (1 - down)}) rotate({22 + 12 * Math.sin(a)})"
      opacity={Math.min(1, 3 * down)}><BalloonWhisk /></g
    >
  {/if}
{/snippet}

{#snippet cupPour(
  time: number,
  x: number,
  y: number,
  color: string,
  fraction: number,
  height = 60,
)}
  {@const tip = ease(time, 0, 0.21) - ease(time, 0.69, 0.84)}
  {@const out = ease(time, 0.75, 1)}
  {@const head = part(time, 0.17, 0.27)}
  {@const tail = part(time, 0.63, 0.74)}
  {#if out < 1}
    <g
      transform="translate({x + 78 * out} {y - height - 47 * out}) rotate({-67 *
        tip}) scale(.83) translate(27 25)"
      >{@render measuringCup(fraction * (1 - ease(time, 0.17, 0.67)), color)}</g
    >
  {/if}
  {#if head > tail}
    <path
      d="M{x} {y - height} Q{x - 5} {y - height + 15} {x - 5} {y}"
      fill="none"
      stroke={color}
      stroke-width="5.5"
      pathLength="1"
      stroke-dasharray="{head - tail} 2"
      stroke-dashoffset={-tail}
    />
  {/if}
{/snippet}

<g
  stroke="#41382d"
  stroke-width="2"
  stroke-linecap="round"
  stroke-linejoin="round"
>
  <g transform="translate(146 120) scale(1.13)">
    {@render batterBowl(
      mode === "khmer"
        ? `hsl(47 ${70 + 14 * onWhisk}% ${88 - 24 * ease(onWhisk, 0.04, 0.82)}%)`
        : batter,
      mode === "khmer"
        ? Math.min(1, milk * 0.62 + khmerWater * 0.38)
        : mode === "oil"
          ? 1
          : mode === "water"
            ? water
            : 0,
    )}
    {#if mode === "dry"}
      {#each powderDishes as d, i (d.x)}
        {@const deposited = ease(t, d.start + 0.075, d.start + 0.2)}
        {#if deposited > 0}<g opacity={1 - ease(onWhisk, 0.12, 0.87)}
            >{@render mound(
              d.to - 146,
              1,
              [1.25, 0.78, 0.28][i] * deposited,
              d.color,
            )}</g
          >{/if}
      {/each}
      <g opacity={ease(onWhisk, 0.08, 0.8)}>{@render mound(0, 0, 2.1, flour)}</g
      >
    {:else if mode === "water"}
      {#if water < 1}<g opacity={1 - water}>{@render mound(0, 0, 2.1, flour)}</g
        >{/if}
      {#each clumps as [x, y], i (x)}<g
          opacity={water * (1 - ease(onWhisk, 0.1, 0.79))}
          >{@render mound(x, y, 0.23 + (i % 2) * 0.08, flour)}</g
        >{/each}
    {:else if mode === "oil"}
      {#each clumps as [x, y], i (x)}<ellipse
          cx={x * Math.min(1, 2 * onWhisk + 0.25) + 5}
          cy={y}
          rx={4 + (i % 4)}
          ry={1.6 + (i % 3) * 0.45}
          fill="#c79e37"
          stroke="#e1b54d"
          stroke-width=".7"
          opacity={oil * (1 - ease(onWhisk, 0.2, 0.79))}
        />{/each}
    {:else}
      <g opacity={1 - ease(onWhisk, 0.07, 0.78)}>
        {@render mound(-22, 0, 1.12 - 0.85 * milk, "#f3edda")}{@render mound(
          13,
          2,
          0.75 - 0.48 * milk,
          "#fff9ec",
        )}{@render mound(35, 0, 0.44, "#e3a32f")}
        <path
          d="M13 -3 q13 -2 23 1 t-13 5 q-12 0 -19 2"
          fill="none"
          stroke="#ddac3b"
          stroke-width={1 + 4 * milk}
          opacity={milk}
        />
      </g>
    {/if}
    {#if onWhisk > 0 && onWhisk < 1}<g
        opacity={Math.sin(Math.PI * onWhisk)}
        fill="none"
        stroke={mode === "khmer" ? "#d39e3b" : "#cda566"}
        stroke-width="1.4"
        ><path d="M-45 0 C-35 -9 -6 -10 15 -7 M44 0 Q38 8 -5 8" /></g
      >{/if}
  </g>
  {#if mode === "dry"}
    {#each powderDishes as d, i (d.x)}
      {@const u = part(t, d.start, d.start + 0.28)}
      {@const down = ease(u, 0, 0.26)}
      {@const out = ease(u, 0.67, 1)}
      {@const dropped = ease(u, 0.26, 0.7)}
      {@const lip = i === 0 ? 68 : i === 1 ? -68 : -9}
      {@const landing = 146 + (d.to - 146) * 1.13}
      {@const x = mix(d.x + lip * d.size, landing, down) + 60 * out}
      {@const y = 53 + 12 * down - 70 * out}
      {#if out < 1}
        <g
          transform="translate({x} {y}) rotate({(i === 0 ? 51 : -51) *
            down}) scale({d.size}) translate({-lip} 0)"
        >
          {#if i === 2}{@render spoon()}{:else}{@render bowl()}{/if}
          {#if dropped < 1}{@render mound(
              0,
              -2,
              (i === 2 ? 0.54 : 1.8) * (1 - dropped),
              d.color,
            )}{/if}
        </g>
        {#if u > 0.23 && u < 0.73}<path
            d="M{x} {y} Q{x} {y + 19} {landing} 120"
            fill="none"
            stroke={d.color}
            stroke-width={i === 2 ? 2.3 : 5.7}
            stroke-dasharray="2 3"
          />{/if}
      {/if}
    {/each}
  {:else if mode === "water"}
    {@render cupPour(part(t, 0, 0.77), 149, 120, "#a8cfd8", 1)}
  {:else if mode === "oil"}
    {@render oilBottle(t)}
  {:else}
    <!-- Coconut milk is in a separate bowl; the water is in the graduated jug. -->
    {@const mt = part(t, 0, 0.38)}
    {@const tip = ease(mt, 0, 0.24) - ease(mt, 0.71, 0.86)}
    {@const out = ease(mt, 0.76, 1)}
    {#if out < 1}
      <g
        transform="translate({110 - 82 * out} {60 - 50 * out}) rotate({55 *
          tip}) scale(.51) translate(-65 0)"
        >{@render batterBowl("#fff8e4", 1 - milk)}</g
      >
      {#if mt > 0.2 && mt < 0.76}<path
          d="M110 60 q8 18 2 58"
          fill="none"
          stroke="#fff6de"
          stroke-width={5 * Math.sin(Math.PI * part(mt, 0.2, 0.76))}
        />{/if}
    {/if}
    {#if t >= 0.32}{@render cupPour(
        part(t, 0.32, 0.71),
        177,
        120,
        "#afd0d6",
        0.75,
      )}{/if}
  {/if}
  {@render beat(146, 120, onWhisk)}
</g>
