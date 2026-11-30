<svelte:options namespace="svg" />

<script lang="ts">
  import ChefKnife from "./ChefKnife.svelte";
  import Dice from "./ShakshukaDice.svelte";
  import OnionPrep from "./OnionPrep.svelte";
  import RatatouilleCuts from "./RatatouilleCuts.svelte";
  import FavaPrep from "./FavaPrep.svelte";
  import {
    board,
    bowl,
    onionDie,
    part,
    mix,
    ease,
  } from "./ZucchiniKitchen.svelte";
  import {
    tomato,
    whole,
    pepperInterior,
    towel,
    shower,
  } from "./RatatouilleFood.svelte";
  import { spoon } from "./StuffedPepperFood.svelte";
  import { steam } from "./ChickenCouscousTools.svelte";
  import { pourWater, sites } from "./MejadraKitchen.svelte";
  let { step, progress: p }: { step: number; progress: number } = $props();
  const id = $props.id();
  const onion = sites(13);
  const sides = [-1, 1];
  const positions = [
    [83, 104],
    [151, 98],
    [216, 101],
    [113, 143],
    [184, 145],
  ];
  const packed = [
    [-26, -6],
    [0, -9],
    [26, -4],
    [-14, 6],
    [12, 7],
  ];
</script>

{#snippet cross(t: number)}
  <path
    d="M-9 -11 L8 0"
    pathLength="1"
    stroke-dasharray="1"
    stroke-dashoffset={1 - part(t, 0, 0.49)}
    fill="none"
    stroke="#f8bb8d"
    stroke-width="2.3"
  />
  <path
    d="M9 -11 L-8 1"
    pathLength="1"
    stroke-dasharray="1"
    stroke-dashoffset={1 - part(t, 0.51, 1)}
    fill="none"
    stroke="#f8bb8d"
    stroke-width="2.3"
  />
{/snippet}
{#snippet cutPepper()}
  {@const slice = ease(p, 0.08, 0.28)}
  {@const open = ease(p, 0.29, 0.49)}
  {#each sides as side, i (side)}
    {@const core = ease(p, 0.55 + i * 0.16, 0.79 + i * 0.16)}
    <g transform="translate(145 {117 + side * 25 * open}) scale(1.05)">
      {#if open < 1}
        <clipPath id="{id}-pep-{i}"
          ><rect
            x="-60"
            y={i === 0 ? -37 : 0}
            width="120"
            height="37"
          /></clipPath
        >
        <g clip-path="url(#{id}-pep-{i})" opacity={1 - open}
          >{@render whole("pepper", 1)}</g
        >
      {/if}
      {#if open > 0}<g opacity={open} transform="scale(.93 .72)"
          >{@render pepperInterior(id, 1, core)}</g
        >{/if}
    </g>
  {/each}
  {#if p <= 0.34}<ChefKnife
      transform="translate({mix(95, 196, slice)} {117 -
        19 * (1 - ease(p, 0.01, 0.08)) -
        32 * ease(p, 0.28, 0.34)}) rotate(-8) scale(.8) translate(48 22)"
    />{/if}
{/snippet}
{#snippet bath(x: number, cold: boolean, water: number)}
  <g transform="translate({x} 132) scale(.94 .86)">
    {@render bowl()}
    {#if water > 0}<ellipse
        cy="-1.6"
        rx={65 * water}
        ry={14 * water}
        fill={cold ? "#8ebbc5" : "#b0c9bd"}
        stroke={cold ? "#7295aa" : "#809f99"}
        stroke-width="1.2"
      />{/if}
  </g>
{/snippet}
{#snippet wetTomato(x: number, y: number, submerged: number)}
  <g transform="translate({x} {y}) scale(.54)"
    >{@render tomato(0)}{@render cross(1)}
    {#if submerged > 0}<path
        d="M-25 8 Q0 16 24 7 Q17 25 0 20 Q-14 25 -25 8Z"
        fill="#9bc2c3"
        opacity={0.57 * submerged}
        stroke="none"
      />{/if}
  </g>
{/snippet}
{#snippet peeling(i: number, t: number)}
  {@const pull = ease(t, 0.06, 0.82)}
  {@const leave = ease(t, 0.64, 0.98)}
  <mask
    id="{id}-skin-{i}"
    maskUnits="userSpaceOnUse"
    x="-34"
    y="-32"
    width="72"
    height="68"
    ><rect
      x="-34"
      y="-32"
      width="72"
      height="68"
      fill="white"
      stroke="none"
    /><ellipse
      cy="-6"
      rx={38 * pull}
      ry={34 * pull}
      fill="black"
      stroke="none"
    /></mask
  >
  {@render tomato(1)}
  {#if pull < 1}<g mask="url(#{id}-skin-{i})"
      >{@render tomato(0)}{@render cross(1)}</g
    >{/if}
  {#if pull > 0 && leave < 1}
    {#each sides as side (side)}<g
        transform="translate({side * (5 + 19 * pull + 15 * leave)} {-4 +
          7 * pull +
          13 * leave}) scale({side} 1) rotate({-15 + 50 * pull})"
        opacity={1 - leave}
      >
        <path
          d="M-2 2 q3 -6 0 -12 q-3 -8 2 -12 q8 -3 10 3 q-7 -1 -4 6 q5 13 -4 19Z"
          fill="#ca503c"
          stroke="#994a37"
          stroke-width="1.1"
        />
        <path
          d="M3 -17 q-1 6 2 11"
          stroke="#f0aa89"
          fill="none"
          stroke-width="1.6"
        />
      </g>{/each}
  {/if}
{/snippet}

{#if step === 1}
  <OnionPrep
    action={p < 0.34 ? "peel" : "dice"}
    progress={p < 0.34 ? part(p, 0, 0.34) : part(p, 0.34, 1)}
  />
{:else if step === 2}
  {@render board()}{@render cutPepper()}
{:else if step === 3}
  {@const wet = ease(p, 0.03, 0.19) - ease(p, 0.59, 0.9)}
  {@render board()}
  {#each sides as side (side)}<g
      transform="translate(145 {117 + 25 * side}) scale(.977 .756)"
      >{@render pepperInterior(id, 1, 1)}
      {#if wet > 0}<g
          opacity={wet * 0.75}
          fill="#bedce1"
          stroke="#879fa2"
          stroke-width=".8"
          >{#each [-27, -8, 14, 30] as x, i (x)}<ellipse
              cx={x}
              cy={Math.sin(i * 3 + side) * 12}
              rx="2.4"
              ry="1.7"
            />{/each}</g
        >{/if}
    </g>{/each}
  {#if p < 0.58}{@render shower(
      135 + 43 * Math.sin(p * 8),
      28,
      86,
      ease(p, 0.02, 0.1) - ease(p, 0.43, 0.57),
    )}{/if}
  {#if p > 0.45 && p < 0.98}{@const wipe = part(p, 0.46, 0.96)}<g
      transform="translate({57 + 178 * wipe} {119 +
        15 * Math.sin(wipe * Math.PI * 2)}) rotate(-10) scale(.79 1.15)"
      opacity={ease(wipe, 0, 0.15) - ease(wipe, 0.85, 1)}
      >{@render towel(wet)}</g
    >{/if}
{:else if step === 4}
  {@render board()}
  <g transform="translate(251 116) scale(.52 .57)"
    >{@render bowl()}
    {#each onion as s (s.i)}<g
        transform="translate({s.x * 50} {-4 + s.y * 12}) rotate({s.angle})"
        >{@render onionDie()}</g
      >{/each}
  </g>
  {#each sides as side, i (side)}
    {@const t = part(p, i * 0.34, i * 0.34 + 0.34)}
    {@const move = ease(p, 0.69 + i * 0.09, 0.89 + i * 0.09)}
    <g
      transform="translate({mix(145, 251 + side * 6, move)} {mix(
        117 + side * 25,
        109,
        move,
      ) -
        29 * Math.sin(move * Math.PI)}) scale({mix(1.23, 0.43, move)} {mix(
        0.965,
        0.34,
        move,
      )})"
    >
      <Dice
        kind="pepper"
        red
        progress={t}
        knife={p >= i * 0.34 && p < (i + 1) * 0.34}
      />
    </g>
  {/each}
{:else if step === 5}
  <RatatouilleCuts step={8} progress={p} />
{:else if step === 6}
  <FavaPrep step={7} progress={p} />
{:else if step === 7}
  {@render board()}
  {#each positions as [x, y], i (x)}
    {@const t = part(p * 5 - i, 0.02, 0.92)}
    <g transform="translate({x} {y}) scale(.89)"
      >{@render tomato(0)}{@render cross(t)}</g
    >
    {#if p * 5 >= i && p * 5 < i + 1 && t < 1}
      {@const b = t <= 0.5 ? part(t, 0, 0.49) : part(t, 0.51, 1)}
      <ChefKnife
        transform="translate({x +
          0.89 * (t <= 0.5 ? -9 + 17 * b : 9 - 17 * b)} {y +
          0.89 * (-11 + 12 * b)}) rotate(-8) scale(.54) translate(48 22)"
      />
    {/if}
  {/each}
{:else if step === 8 || step === 9}
  {@const water = step === 8 ? ease(p, 0.2, 0.77) : 1}
  {@render bath(87, false, water)}
  {#if step === 9}{@render bath(232, true, 1)}{/if}
  {#each packed as [x, y], i (x)}
    {@const t = step === 9 ? part(p * 5 - i, 0, 1) : 0}
    {@const travel = ease(t, 0.16, 0.82)}
    {@const sy =
      mix(125 + y, 125 + y, travel) - 52 * Math.sin(Math.PI * travel)}
    {@const sx = mix(87 + x, 232 + x, travel)}
    {#if t > 0 && t < 1}<g
        transform="translate({sx} {sy +
          6 +
          13 * (1 - ease(t, 0, 0.19)) +
          10 * ease(t, 0.81, 1)}) scale(.67)"
        opacity={ease(t, 0, 0.1) - ease(t, 0.9, 1)}>{@render spoon()}</g
      >{/if}
    {@render wetTomato(sx, sy, water * (1 - Math.sin(travel * Math.PI)))}
  {/each}
  {#if step === 8}<g opacity={water * 0.8}>{@render steam(90, 108, p)}</g
    >{@render pourWater(p, 88, 124)}
  {:else}<g opacity={0.58}>{@render steam(85, 109, p)}</g>{/if}
{:else if step === 10 || step === 11}
  {@render board()}
  {#each positions as [x, y], i (x)}
    {@const t = part(p * 5 - i)}
    {#if step === 10}<g transform="translate({x} {y}) scale(.89)"
        >{@render peeling(i, t)}</g
      >
    {:else}<g transform="translate({x} {y}) scale(.65 .77)"
        ><Dice
          kind="tomato"
          peeled
          progress={t}
          knife={p * 5 >= i && p * 5 < i + 1}
        /></g
      >{/if}
  {/each}
{/if}
