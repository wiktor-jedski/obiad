<svelte:options namespace="svg" />

<script lang="ts">
  import KitchenOven from "./KitchenOven.svelte";
  import ChefKnife from "./ChefKnife.svelte";
  import BalloonWhisk from "./BalloonWhisk.svelte";
  import Prep from "./FalafelPitaPrep.svelte";
  import {
    board,
    bowl,
    spoon,
    ease,
    mix,
    part,
  } from "./ZucchiniKitchen.svelte";
  import { feeder, transfer } from "./PotatoSaladFood.svelte";
  import { steam } from "./ChickenCouscousTools.svelte";
  import {
    patty,
    tray,
    pattySites,
    ribbon,
    wedgelip,
    disc,
    onionArc,
    pitaBack,
    pitaFront,
    pitaCap,
  } from "./FalafelPitaFood.svelte";
  let { step, progress: p }: { step: number; progress: number } = $props();
  const garlic = Array.from({ length: 12 }, (_, i) => ({
    x: 129 + ((i * 11) % 24),
    y: 119 + ((i * 5) % 9),
  }));
  const spice = Array.from({ length: 25 }, (_, i) => ({
    x: 178 + Math.cos(i * 2.4) * Math.sqrt(i) * 1.8,
    y: 121 + Math.sin(i * 2.4) * Math.sqrt(i) * 0.9,
  }));
  const filling = [
    { kind: "lettuce", x: -39, y: -37, a: -7 },
    { kind: "lettuce", x: 3, y: -38, a: 28 },
    { kind: "lettuce", x: 42, y: -35, a: -19 },
    { kind: "falafel", x: -20, y: -37, a: -15 },
    { kind: "falafel", x: 19, y: -38, a: 13 },
    { kind: "tomato", x: 0, y: -34, a: -45 },
    { kind: "tomato", x: 39, y: -34, a: 17 },
    { kind: "cucumber", x: -42, y: -29, a: 7 },
    { kind: "cucumber", x: 7, y: -28, a: -24 },
    { kind: "pickle", x: 32, y: -28, a: 18 },
    { kind: "pickle", x: -32, y: -26, a: -8 },
    { kind: "onion", x: -9, y: -27, a: 67 },
    { kind: "onion", x: 17, y: -25, a: 87 },
  ];
</script>

{#snippet prepared(load: number, warm: number)}
  {@render tray()}
  {#if load < 1}{@render feeder(load)}{/if}
  {#each pattySites as s, i (s)}
    <g transform={transfer(load, i, pattySites.length, s.x, s.y, s.angle, 0.88)}
      >{@render patty()}
      {#if warm < 1}<path
          d="M-7 -7 l3 -1 m5 0 l2 .6 m-6 3 l1 .3"
          fill="none"
          stroke="#e9e3ca"
          opacity={0.78 * (1 - warm)}
          stroke-width="2"
        />{/if}
    </g>
  {/each}
{/snippet}
{#snippet baking()}
  {@const inside = ease(p, 0.02, 0.22) - ease(p, 0.79, 0.98)}
  {@const close = ease(p, 0.23, 0.33) - ease(p, 0.68, 0.78)}
  {@const warm = ease(p, 0.34, 0.72)}
  <KitchenOven heat={1} door={1 - close} setting="230°C" timing="8–10 min">
    <g
      transform="translate({mix(149, 160, inside)} {mix(
        149,
        114,
        inside,
      )}) scale({mix(0.86, 0.61, inside)}) translate(-156 -118)"
    >
      {@render prepared(1, warm)}
      {#if warm > 0}<g opacity={warm}>{@render steam(163, 85, p)}</g>{/if}
    </g>
  </KitchenOven>
{/snippet}

{#snippet sauce()}
  {@const dip = ease(p, 0, 0.2) - ease(p, 0.84, 1)}
  {@const lap = part(p, 0.17, 0.89) * Math.PI * 7}
  {@const mixed = ease(p, 0.22, 0.85)}
  <g transform="translate(160 124) scale(1.09)">{@render bowl()}</g>
  <ellipse
    cx="160"
    cy="124"
    rx="68"
    ry="14"
    fill="#d5b889"
    stroke="#ac976e"
    stroke-width="1.1"
  />
  <g opacity={1 - mixed}>
    <path
      d="M108 122 q17 -10 34 -5 q8 2 17 2 q-6 12 -23 10 q-20 1 -28 -7Z"
      fill="#b79162"
      stroke="#a58460"
      stroke-width="1.4"
    />
    <path d="M151 115 q20 -8 42 -2 q-4 5 -31 8Z" fill="#e2d794" stroke="none" />
    <path
      d="M176 130 q17 -7 33 -7 q8 2 -1 5 q-12 5 -32 2Z"
      fill="#dbe1bf"
      stroke="none"
    />
    {#each garlic as s (s)}<path
        d="M{s.x} {s.y} l2 -2 l3 1 l-1 2Z"
        fill="#f2dfb6"
        stroke="#ba9d72"
        stroke-width=".65"
      />{/each}
    {#each spice as s (s)}<circle
        cx={s.x}
        cy={s.y}
        r="1.4"
        fill="#b8603a"
        stroke="none"
      />{/each}
  </g>
  {#if mixed > 0}<ellipse
      cx="160"
      cy="124"
      rx="68"
      ry="14"
      fill="#d9bb8d"
      opacity={mixed}
      stroke="none"
    />{/if}
  {#if dip > 0}<path
      d="M126 124 Q152 {116 + 3 * Math.sin(lap)} 188 122 Q193 128 164 129"
      fill="none"
      stroke="#f1d8ae"
      stroke-width="2.4"
      opacity={dip}
    />{/if}
  <g
    transform="translate({163 + 29 * Math.sin(lap)} {mix(71, 122, dip) +
      4 * Math.cos(lap)}) rotate({18 + 10 * Math.sin(lap)})"
    opacity={1 - ease(p, 0.89, 1)}><BalloonWhisk /></g
  >
{/snippet}

{#snippet sandwich()}
  {@const cut = step === 10 ? ease(p, 0.09, 0.55) : 1}
  {@const trimmed = step === 10 ? ease(p, 0.55, 0.81) : 1}
  {@const open = step === 10 ? ease(p, 0.69, 0.96) : 1}
  {@const fill = step === 11 ? p : Number(step > 11)}
  {@render board()}
  <g transform="translate(155 118) scale(.96)">
    <!-- An intact back and front meet along the sides and curved base. Only the trimmed strip leaves. -->
    <g
      transform="translate({96 * trimmed} {74 * trimmed -
        29 * Math.sin(Math.PI * trimmed)}) rotate({31 *
        trimmed} 0 -41) scale({1 - 0.25 * trimmed})">{@render pitaCap()}</g
    >
    {@render pitaBack(open)}
    {#if step >= 11}
      {#each filling as f, i (f)}
        {@const k = f.kind === "falafel" ? i - 3 : i < 3 ? i + 2 : i}
        {@const move = ease(fill, 0.015 + 0.057 * k, 0.2 + 0.057 * k)}
        {#if move > 0}<g
            transform="translate({mix(30 + ((i % 3) - 1) * 30, f.x, move)} {mix(
              -119,
              f.y,
              move,
            ) -
              6 * Math.sin(Math.PI * move)}) rotate({f.a * move})"
            opacity={Math.min(1, move * 6)}
          >
            {#if f.kind === "falafel"}{@render patty()}{:else if f.kind === "lettuce"}{@render ribbon(
                i,
              )}{:else if f.kind === "tomato"}{@render wedgelip()}{:else if f.kind === "onion"}{@render onionArc()}{:else}<g
                transform="scale(.73 .61)"
                >{@render disc(f.kind === "pickle")}</g
              >{/if}
          </g>{/if}
      {/each}
    {/if}
    {#if step === 12}
      {@const drizzle = ease(p, 0.15, 0.57)}
      {@const hot = ease(p, 0.77, 0.94)}
      {@const line = "M-42 -34 q7 -9 14 -2 t14 0 t14 0 t14 0 t14 0 t14 -1"}
      <path
        d={line}
        pathLength="1"
        stroke-dasharray="{drizzle} 1"
        stroke-width="3.5"
        fill="none"
        stroke="#f4dbab"
        opacity={Number(drizzle > 0)}
      />
      <path
        d="M-32 -31 q5 -6 11 -2 m7 -2 q7 5 13 1 m8 -1 q6 -5 11 -1"
        pathLength="1"
        stroke-dasharray="{hot} 1"
        stroke-width="2.3"
        fill="none"
        stroke="#ad4e37"
        opacity={Number(hot > 0)}
      />
    {/if}
    {@render pitaFront(open)}
    {#if step === 10 && trimmed === 0}
      <!-- The whole loaf has no pre-drawn cut. Expose the line only behind the entering knife. -->
      <path d="M-54 -38H54" stroke="#d5a570" stroke-width="5" />
      {#if cut > 0}<path
          d="M55 -38 H{55 - 110 * cut}"
          stroke="#93663e"
          stroke-width="1.8"
        />{/if}
    {/if}
    {#if step === 10 && p < 0.74}
      {@const enter = ease(p, 0, 0.09)}
      {@const leave = ease(p, 0.56, 0.74)}
      <ChefKnife
        transform={`translate(${mix(94, 57, enter) - 114 * cut - 20 * leave} ${-38 - 8 * (1 - enter) - 53 * leave}) scale(.83) translate(48 22)`}
      />
    {/if}
    {#if step === 12}
      {@const rich = p < 0.67}
      {@const local = rich ? part(p, 0, 0.68) : part(p, 0.68, 1)}
      {@const pour = rich ? ease(p, 0.15, 0.57) : ease(p, 0.77, 0.94)}
      {@const reach = ease(local, 0, 0.18) - ease(local, 0.84, 1)}
      {@const x = rich ? mix(-42, 42, pour) : mix(-32, 18, pour)}
      {@const y = -65 - 29 * (1 - reach)}
      {#if pour > 0 && pour < 1}<path
          d="M{x} {y} q-1 12 0 {31 + 2 * Math.sin(pour * Math.PI * 10)}"
          fill="none"
          stroke={rich ? "#ecd1a3" : "#b6563c"}
          stroke-width={rich ? 2.9 : 2.1}
        />{/if}
      {#if local < 1}<g
          transform="translate({x + 32 * (1 - reach)} {y}) rotate({-17 *
            reach}) scale(.78)"
          opacity={1 - ease(local, 0.84, 1)}
        >
          {@render spoon()}
          {#if pour < 1}<ellipse
              rx={13 * (1 - 0.65 * pour)}
              ry={4.5 * (1 - 0.7 * pour)}
              transform="rotate(-20)"
              fill={rich ? "#e1c096" : "#a44f35"}
              stroke="none"
            />{/if}
        </g>{/if}
    {/if}
  </g>
{/snippet}

<g
  stroke="#423b30"
  stroke-width="1.9"
  stroke-linecap="round"
  stroke-linejoin="round"
>
  {#if step === 1}<KitchenOven heat={ease(p, 0.07, 0.87)} setting="230°C" />
  {:else if step === 2}{@render prepared(part(p, 0.01, 0.95), 0)}
  {:else if step === 3}{@render baking()}
  {:else if step === 4 || (step >= 6 && step <= 9)}<Prep {step} progress={p} />
  {:else if step === 5}{@render sauce()}
  {:else if step >= 10 && step <= 12}{@render sandwich()}{/if}
</g>
