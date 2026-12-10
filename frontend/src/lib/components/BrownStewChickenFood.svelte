<svelte:options namespace="svg" />

<script module lang="ts">
  import ChickenBreast, { breastOutline } from "./ChickenBreast.svelte";
  import {
    drumstick,
    defs,
  } from "./BakedChickenDrumsticksWithPotatoesFood.svelte";
  import { bowl, onionDie } from "./ZucchiniKitchen.svelte";
  import { carrotDie } from "./PoultryHeartGoulashFood.svelte";
  export { defs, portion, chopped, speck, vegetables, mixingBowl, film, dust };
  export const cuts = [
    { x: -46, y: -8, a: -12 },
    { x: 0, y: -9, a: 9 },
    { x: 42, y: -8, a: -13 },
    { x: -42, y: 7, a: 12 },
    { x: 1, y: 7, a: -6 },
    { x: 44, y: 7, a: 13 },
  ];
  export const bits = Array.from({ length: 54 }, (_, i) => {
    const r = Math.sqrt((i + 0.5) / 54),
      a = i * 2.39996;
    return {
      i,
      u: Math.cos(a) * r,
      v: Math.sin(a) * r,
      k: i % 6,
      a: (i * 53) % 180,
    };
  });
  export const sauce = "#805139",
    milk = "#fbf4df";
  const wing =
    "M-26 1 Q-26 -5 -20 -10 Q-14 -14 -7 -12 Q0 -11 4 -4 L12 -8 Q16 -13 21 -10 Q23 -8 19 -4 L11 4 Q7 9 2 7 L-5 4 Q-12 13 -20 11 Q-27 10 -26 1Z";
</script>

{#snippet portion(id: string, i: number, brown = 0, soy = 0)}
  {#if i < 2}
    <path d={wing} fill="url(#{id}-raw)" stroke="#9f7061" stroke-width="1.7" />
    {#if brown > 0}<path
        d={wing}
        fill="url(#{id}-brown)"
        opacity={brown}
        stroke="#996945"
        stroke-width="1.5"
      />{/if}
    <path
      d="M-23 0 Q-17 -12 -9 -9 M-18 7 Q-11 7 -6 0 Q-1 -5 3 2 Q6 5 10 0 L17 -6"
      stroke={brown > 0.48 ? "#b07645" : "#cf9b89"}
      stroke-width="2"
      fill="none"
    />
    <path
      d="M-21 -4 l5 -3 m8 5 2 -1"
      stroke={brown > 0.48 ? "#f0c083" : "#f9d8bd"}
      fill="none"
      stroke-width="1.8"
    />
  {:else if i < 4}
    <g transform="scale(.54)">{@render drumstick(id, 0, brown)}</g>
  {:else}
    <g transform="scale(.44) translate(-154 -121)">
      <ChickenBreast />
      {#if brown > 0}<g opacity={brown}
          ><ChickenBreast cooked /><path
            d={breastOutline}
            fill="#bc854a"
            opacity=".32"
            stroke="none"
          /><path
            d="M110 111 q7 -11 21 -10 m18 8 q8 0 15 5 m-37 16 q9 -6 16 -7"
            stroke="#99643a"
            stroke-width="3"
            fill="none"
          /></g
        >{/if}
    </g>
  {/if}
  {#if soy > 0}<g opacity={soy}>
      <path
        d="M-17 1 q2 -7 8 -6 q5 -2 9 .5 q-9 0 -12 7 q-4 3 -5 -1Z"
        fill="#9a5c3a"
        opacity=".60"
        stroke="none"
      />
      <path
        d="m-14 -2 3 -1 m4 6 2 -1 m-3 -8 2 1"
        stroke="#5d6440"
        stroke-width="1.35"
      />
    </g>{/if}
{/snippet}

{#snippet chopped(k: number, i: number)}
  {#if k === 0}
    <path
      d="m-4 -1 2 -4 5 1 1 5 -5 2Z"
      fill="#df6544"
      stroke="#9b402d"
      stroke-width=".9"
    /><path
      d="m-1 -2 1 2 2 -1"
      stroke="#f9b273"
      stroke-width="1.2"
      fill="none"
    />
  {:else if k === 1}
    <ellipse
      rx="3.5"
      ry="2.5"
      fill={i % 3 ? "#8db16a" : "#d6dea3"}
      stroke="#4f824e"
      stroke-width="1.1"
    /><ellipse rx="1.4" ry="1" fill="#68894d" stroke="none" />
  {:else if k === 2}<g transform="scale(.74)">{@render onionDie()}</g>
  {:else if k === 3}<path
      d="m-3 -.5 1.6 -2.6 3.2 .3 1.2 2.4 -3.2 2Z"
      fill="#f2dfaf"
      stroke="#b79b70"
      stroke-width=".75"
    />
  {:else if k === 4}<path
      d="m-4 -2 6 -1.7 2 1.7 -1 4 -6 .3Z"
      fill="#c54731"
      stroke="#913b2b"
      stroke-width=".9"
    /><path d="m-2 -1 4 -.6" stroke="#ed8663" stroke-width="1.1" />
  {:else}<g transform="scale(.48)">{@render carrotDie()}</g>{/if}
{/snippet}

{#snippet speck(i: number, allspice: boolean)}
  {#if allspice}<path
      d="m-1.6 -.4 .9 -1.4 2 .7 .2 1.6 -1.7 .6Z"
      fill="#534032"
      stroke="none"
    />
  {:else}<path
      d="M-2.1 .7 Q-1 -1.7 2 -.9 Q1 1.2 -2.1 .7Z"
      fill={i % 2 ? "#586946" : "#929457"}
      stroke="none"
    />{/if}
{/snippet}

{#snippet vegetables(
  rx: number,
  ry: number,
  carrot = false,
  swirl = 0,
  scale = 1,
)}
  {#each bits as b (b.i)}
    {#if carrot || b.k !== 5}
      <g
        transform="translate({rx *
          (b.u * Math.cos(swirl) - b.v * Math.sin(swirl))} {ry *
          (b.v * Math.cos(swirl) + b.u * Math.sin(swirl))}) rotate({b.a +
          swirl * 38}) scale({scale})">{@render chopped(b.k, b.i)}</g
      >
    {/if}
  {/each}
{/snippet}
{#snippet mixingBowl(juice = 0, seasoned = false)}
  {@render bowl()}
  {#if juice > 0}<ellipse
      rx={63 * Math.sqrt(juice)}
      ry={13.5 * Math.sqrt(juice)}
      fill={seasoned ? sauce : "#e5e3a8"}
      stroke="none"
    />{/if}
{/snippet}
{#snippet film()}
  <path
    d="M-72 -.5 Q-72 -12 -56 -17 Q-35 -27 1 -26 Q37 -27 56 -17 Q72 -13 72 -.5 Q68 16 1 18 Q-54 18 -72 4Z"
    fill="#dfefeb"
    fill-opacity=".35"
    stroke="#a8c9c7"
    stroke-width="1.8"
  />
  <path
    d="M-65 -3 q12 -11 25 -14 m4 -2 12 -3 m60 5 18 10 m1 8 8 -2"
    fill="none"
    stroke="#edf6e9"
    stroke-width="2"
  />
{/snippet}
{#snippet dust()}
  <path
    d="M-11 2 Q-10 -2 -5 -3 Q-1 -8 3 -5 Q6 -5 8 -2 L12 1 Q7 5 -2 4 Q-8 5 -11 2Z"
    fill="#fff9e6"
    stroke="#cfc6ac"
    stroke-width="1.1"
  /><path
    d="m-5 .6 1 -.5 m4 -3 1 .5 m4 2 1 .2"
    stroke="#ddd2b8"
    stroke-width="1"
  />
{/snippet}
