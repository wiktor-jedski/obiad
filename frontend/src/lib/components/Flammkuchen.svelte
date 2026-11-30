<svelte:options namespace="svg" />

<script lang="ts">
  import ChefKnife from "./ChefKnife.svelte";
  import KitchenOven from "./KitchenOven.svelte";
  import WoodenSpoon from "./WoodenSpoon.svelte";
  import CarbonaraCut from "./CarbonaraCut.svelte";
  import OnionPrep, { peeledOnion } from "./OnionPrep.svelte";
  import MejadraOnion from "./MejadraOnion.svelte";
  import {
    board,
    bowl,
    spoon,
    part,
    mix,
    ease,
  } from "./ZucchiniKitchen.svelte";
  import { dough, roller } from "./PierogiDough.svelte";
  import { cloth } from "./PierogiFood.svelte";
  import { tray } from "./FalafelPitaFood.svelte";
  import { pancetta } from "./CarbonaraFood.svelte";
  let { step, progress: p }: { step: number; progress: number } = $props();
  const id = $props.id();
  const toppings = Array.from({ length: 43 }, (_, i) => ({
    onion: i % 2 === 0,
    x: ((i % 7) - 3) * 0.263 + 0.035 * Math.sin(i * 2),
    y: (Math.floor(i / 7) - 2.65) * 0.278 + 0.045 * Math.cos(i),
    angle: ((i * 37) % 120) - 60,
    bx: Math.cos(i * 2.399) * Math.sqrt(i / 43),
    by: Math.sin(i * 2.399) * Math.sqrt(i / 43),
  }));
  const halves = [0, 1];
</script>

{#snippet ring(bake = 0)}
  <path
    d="M-11 0 Q-10 -7 -1 -7 Q7 -8 12 -2 Q9 -4 5 -4 Q-3 -8 -9 1Z"
    fill={`hsl(47 59% ${87 - 24 * bake}%)`}
    stroke={`hsl(39 34% ${56 - 15 * bake}%)`}
    stroke-width="1.1"
  />
{/snippet}
{#snippet topping(onion: boolean, bake = 0)}
  {#if onion}{@render ring(bake)}{:else}<g transform="scale(.7 .58)"
      >{@render pancetta(bake)}</g
    >{/if}
{/snippet}
{#snippet parchment()}
  <path
    d="M65 80 l20 1 43 -2 69 1 47 -1 4 5 18 53 -34 1 -52 -1 -72 1 -59 -1 4 -14Z"
    fill="#f3e7d0"
    stroke="#b9ae98"
    stroke-width="1.3"
  />
{/snippet}
{#snippet base(gold = 0)}
  <path
    d="M78 83 Q116 82 138 84 Q161 83 180 83 Q213 82 237 84 L242 94 Q246 109 251 122 Q256 132 248 134 Q215 132 186 134 Q145 133 123 135 L69 134 Q60 134 63 126 L69 105Z"
    fill={`hsl(${41 - 9 * gold} 72% ${82 - 29 * gold}%)`}
    stroke={`hsl(32 44% ${63 - 26 * gold}%)`}
    stroke-width={1.5 + gold}
  />
{/snippet}
{#snippet dressed(amount: number, gold = 0)}
  {@render base(gold)}
  {#if amount > 0}
    <g
      transform="translate(157 109) scale({0.13 + 0.87 * amount} {0.21 +
        0.79 * amount}) translate(-157 -109)"
    >
      <path
        d="M82 88 Q129 85 155 88 T232 89 L245 127 Q229 130 184 128 Q128 131 69 128Z"
        fill={`hsl(45 62% ${91 - 13 * gold}%)`}
        stroke="#ddc89e"
        stroke-width="1.3"
      />
      {#each toppings as a (a)}
        <g
          transform="translate({157 + 100 * a.x} {109 +
            24 * a.y}) rotate({a.angle}) scale(.72 .64)"
          >{@render topping(a.onion, gold)}</g
        >
      {/each}
      {#if gold > 0}<g fill="#a96a2f" stroke="none" opacity={gold * 0.8}
          >{#each toppings.filter((t) => t.onion) as s (s)}<ellipse
              cx={155 + 104 * s.x}
              cy={109 + 25 * s.y}
              rx="2.4"
              ry=".85"
            />{/each}</g
        >{/if}
    </g>
  {/if}
{/snippet}
{#snippet mixed(enter: number, stir: number)}
  <g transform="translate(153 115)"
    >{@render bowl()}
    <ellipse rx="63" ry="14" fill="#fcf0d7" stroke="#dfcfb3" />
    <path
      d="M-46 0 q17 -10 39 -5 t47 0 M-25 7 q15 -5 34 -2"
      fill="none"
      stroke="#e1cfae"
    />
    {#each toppings as a, i (a)}
      {@const drop = ease(enter, i / 94, 0.46 + i / 94)}
      {@const angle = stir * 2 * Math.PI + (a.onion ? 0 : 0.18)}
      {@const x = 51 * (a.bx * Math.cos(angle) - a.by * Math.sin(angle))}
      {@const y = 10 * (a.bx * Math.sin(angle) + a.by * Math.cos(angle))}
      <g
        transform="translate({mix(-73 + a.x * 27, x, drop)} {mix(
          -50 + a.by * 8,
          y,
          drop,
        ) -
          17 * Math.sin(Math.PI * drop)}) rotate({a.angle}) scale(.64)"
        >{@render topping(a.onion)}</g
      >
    {/each}
  </g>
{/snippet}

<g
  stroke="#42382e"
  stroke-width="2"
  stroke-linecap="round"
  stroke-linejoin="round"
>
  {#if step === 1}
    {@const knead = ease(p, 0.08, 0.91)}{@const turn = Math.sin(
      p * Math.PI * 8,
    )}
    <g transform="translate(160 115)"
      >{@render bowl()}
      {#if knead < 1}<g opacity={1 - knead}>
          <ellipse rx="62" ry="13" fill="#c9d6cb" />
          <path
            d="M-50 2 q13 -9 24 -7 l16 -10 20 9 23 5 q-6 7 -44 9Z"
            fill="#f4ead3"
            stroke="#c2b49b"
          />
          <ellipse
            cx="33"
            cy="1"
            rx="17"
            ry="4"
            fill="#e6c45f"
            stroke="#c6a143"
          />
          {#each [-9, -3, 1, 6, 9] as x (x)}<circle
              cx={x}
              cy={-11 + (x % 3)}
              r="1.25"
              fill="#fff"
              stroke="#a99c8c"
              stroke-width=".45"
            />{/each}
        </g>{/if}
      <g
        transform="translate({turn * 4 * knead * (1 - knead)} -2) scale({0.82 *
          knead} {0.68 * knead})"
        >{@render dough(
          1 - knead,
          0.35 + turn * 0.28,
          Math.max(0, turn) * (1 - knead),
        )}</g
      >
      {#if p < 1}<g
          transform="translate({21 * turn * (1 - knead * 0.65)} {-42 *
            ease(p, 0.83, 1)})"
          opacity={1 - ease(p, 0.88, 1)}
        >
          <path
            d="M-3 -77 v47 q0 11 14 13 c22 3 19 24 1 24 q-10 0 -12 -7"
            fill="none"
            stroke="#687b7e"
            stroke-width="6"
          /><path
            d="M-4 -73 v42 q0 11 13 13"
            fill="none"
            stroke="#deece8"
            stroke-width="2"
          /><rect
            x="-14"
            y="-86"
            width="22"
            height="12"
            rx="3"
            fill="#849e9d"
          />
        </g>{/if}
    </g>
  {:else if step === 2}
    <g transform="translate(160 115)"
      >{@render bowl()}<g transform="translate(0 -2) scale(.82 .68)"
        >{@render dough(0)}</g
      ></g
    >
    {@const cover = ease(p, 0.09, 0.75)}<g
      transform="translate({263 - 103 * cover} {48 + 70 * cover}) rotate({16 *
        (1 - cover)}) scale(1.16 1.15)">{@render cloth()}</g
    >
  {:else if step === 3}
    {#if p < 0.19}<OnionPrep action="peel" progress={part(p, 0, 0.19)} />
    {:else if p < 0.385}
      {@render board()}{@const down =
        ease(p, 0.19, 0.26) - ease(p, 0.285, 0.35)}{@const open = ease(
        p,
        0.26,
        0.38,
      )}
      {#each halves as h (h)}
        <clipPath id={`${id}-half${h}`}
          ><rect x={h ? 148 : 96} y="73" width="52" height="79" /></clipPath
        >
        <g
          transform="translate({(h ? 54 : -39) * open} 0) rotate({(h
            ? -74
            : 74) * open} 147 127)"
          ><g clip-path={`url(#${id}-half${h})`}>{@render peeledOnion()}</g></g
        >
      {/each}
      <ChefKnife
        transform={`translate(148 ${86 + 60 * down}) rotate(-89) scale(.8) translate(48 22)`}
      />
    {:else}
      {@const separate = ease(p, 0.86, 0.98)}
      <MejadraOnion progress={part(p, 0.385, 0.865)} />
      {#if separate > 0}
        <g opacity={separate}
          >{@render board()}
          {#each toppings.filter((a) => a.onion) as a, i (a)}
            {@const x = (i % 2 ? 208 : 106) + a.bx * (23 + 12 * separate)}
            <g
              transform="translate({x} {129 +
                a.by * (6 + 15 * separate)}) rotate({a.angle *
                separate}) scale(1.27 .85)">{@render ring()}</g
            >
          {/each}
        </g>
      {/if}
    {/if}
  {:else if step === 4}<CarbonaraCut progress={p} />
  {:else if step === 5}
    {@const enter = part(p, 0.04, 0.45)}{@const stir = part(p, 0.37, 0.93)}
    {#if enter < 1}<g
        transform="translate({80 - 85 * ease(enter, 0.65, 1)} {66 -
          24 * ease(enter, 0.65, 1)}) rotate({14 * enter}) scale(.52)"
        >{@render bowl()}</g
      >{/if}
    {@render mixed(enter, stir)}
    {#if stir > 0 && p < 1}<g opacity={1 - ease(p, 0.91, 1)}
        ><WoodenSpoon
          x={153 + 43 * Math.sin(stir * 4 * Math.PI)}
          y={113 + 8 * Math.cos(stir * 4 * Math.PI)}
          angle={26 + 22 * Math.sin(stir * 4 * Math.PI)}
        /></g
      >{/if}
  {:else if step === 6}<KitchenOven
      heat={ease(p, 0.05, 0.92)}
      setting="250°C"
    />
  {:else if step === 7}
    {@render parchment()}
    {@const flat = ease(p, 0.08, 0.88)}
    <g
      transform="translate(157 109) scale({0.34 + 0.66 * flat} {0.47 +
        0.53 * flat}) translate(-157 -109)"
      opacity={flat}>{@render base()}</g
    >
    {#if flat < 1}<g
        transform="translate(157 110) scale({0.82 + flat} {0.69 - 0.49 * flat})"
        opacity={1 - flat}>{@render dough(0)}</g
      >{/if}
    <g
      transform="translate(158 {92 +
        17 * Math.cos(part(p, 0.04, 0.88) * Math.PI * 5) -
        44 * ease(p, 0.88, 1)}) rotate(-4) scale(.94)"
      opacity={1 - ease(p, 0.9, 1)}>{@render roller()}</g
    >
  {:else if step === 8}
    {@const slide = ease(p, 0.08, 0.9)}{@render tray()}
    <g transform="translate({-88 * (1 - slide)} {37 * (1 - slide)})"
      >{@render parchment()}{@render base()}</g
    >
  {:else if step === 9}
    {@const transfer = ease(p, 0.04, 0.34)}{@const spread = ease(p, 0.32, 0.94)}
    {@render tray()}{@render parchment()}{@render dressed(
      p < 0.32 ? transfer * 0.075 : 0.075 + 0.925 * spread,
    )}
    {#if p < 0.48}<g
        transform="translate({84 - 84 * ease(p, 0.31, 0.48)} {58 -
          33 * ease(p, 0.31, 0.48)}) scale(.55)"
        >{@render bowl()}<ellipse
          rx="60"
          ry="12"
          fill="#faefd7"
        />{#each toppings.slice(0, 19) as a (a)}<g
            transform="translate({a.bx * 59} {a.by * 11}) rotate({a.angle})"
            >{@render topping(a.onion)}</g
          >{/each}</g
      >{/if}
    {#if p < 1}<g
        transform="translate({mix(91, 157, transfer) +
          spread * 77 * Math.sin(spread * 3 * Math.PI)} {mix(
          59,
          109,
          transfer,
        ) +
          spread * 12 * Math.cos(spread * 5 * Math.PI) -
          34 * ease(p, 0.9, 1)}) scale(.87)"
        opacity={1 - ease(p, 0.92, 1)}
        >{@render spoon()}{#if transfer < 1}<ellipse
            rx="12"
            ry="5"
            fill="#faf1d8"
          /><g transform="scale(.56)">{@render ring()}{@render pancetta()}</g
          >{/if}</g
      >{/if}
  {:else if step === 10}
    {@const inside = ease(p, 0.025, 0.22) - ease(p, 0.81, 0.98)}{@const closed =
      ease(p, 0.23, 0.34) - ease(p, 0.7, 0.8)}{@const gold = ease(
      p,
      0.33,
      0.79,
    )}
    <KitchenOven heat={1} setting="250°C" timing="≈20 min" door={1 - closed}>
      <g
        transform="translate(160 {mix(153, 115, inside)}) scale({mix(
          0.94,
          0.67,
          inside,
        )} {mix(0.85, 0.45, inside)}) translate(-157 -118)"
        >{@render tray()}{@render parchment()}{@render dressed(1, gold)}</g
      >
    </KitchenOven>
  {/if}
</g>
