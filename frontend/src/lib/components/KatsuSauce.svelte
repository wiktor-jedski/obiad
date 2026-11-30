<svelte:options namespace="svg" />

<script lang="ts">
  import SoupVessel from "./SoupVessel.svelte";
  import WoodenSpoon from "./WoodenSpoon.svelte";
  import BalloonWhisk from "./BalloonWhisk.svelte";
  import {
    bowl,
    spoon,
    sieve,
    part,
    ease,
    mix,
  } from "./ZucchiniKitchen.svelte";
  import { burner } from "./RisottoPot.svelte";
  import { oilBottle, steam } from "./ChickenCouscousTools.svelte";
  import { onion } from "./ChickenCouscousFood.svelte";
  let { step, progress: p }: { step: number; progress: number } = $props();
  const vegetables = Array.from({ length: 34 }, (_, i) => {
    const a = i * 2.39996,
      r = Math.sqrt((i + 0.5) / 34);
    return {
      i,
      kind: i % 4 === 0 ? "garlic" : i % 4 === 1 ? "carrot" : "onion",
      x: 160 + 52 * r * Math.cos(a),
      y: 113 + 10 * r * Math.sin(a),
      a: ((i * 53) % 83) - 41,
    };
  });
  const specks = Array.from({ length: 20 }, (_, i) => ({
    i,
    dx: ((i * 17) % 47) - 23,
    dy: ((i * 7) % 11) - 5,
  }));
  const bubbles = [
    [-40, 3],
    [-25, -5],
    [-10, 7],
    [6, -4],
    [21, 5],
    [36, -2],
  ];
  const soft = $derived(step === 4 ? ease(p, 0.63, 0.95) : 1);
  const curry = $derived(step === 6 ? ease(p, 0.39, 0.87) : Number(step > 6));
  const stock = $derived(
    step === 7
      ? 0.47 * ease(p, 0.15, 0.32) + 0.53 * ease(p, 0.58, 0.76)
      : Number(step > 7),
  );
  const reduced = $derived(step === 9 ? ease(p, 0.16, 0.93) : Number(step > 9));
  const sauceColor = $derived(
    `rgb(${mix(185, 151, reduced)} ${mix(128, 91, reduced)} ${mix(67, 43, reduced)})`,
  );
  function vegDrop(kind: string, i: number) {
    return (step === 4 && kind !== "carrot") ||
      (step === 5 && kind === "carrot")
      ? ease(p, 0.2 + i * 0.004, 0.4 + i * 0.005)
      : 1;
  }
</script>

{#snippet veg(kind: string, s: number, c: number)}
  {#if kind === "onion"}<g transform="scale(.7 .83)"
      >{@render onion(s, 0.4 * s, c)}</g
    >
  {:else if kind === "carrot"}<ellipse
      rx="7.8"
      ry="3.9"
      fill="#e7994e"
      stroke="#b66d36"
      stroke-width="1.1"
    /><ellipse rx="3.4" ry="1.6" fill="#f2b267" stroke="none" />
  {:else}<path
      d="M-2.9 1 l.3 -3.1 3.5 -1 2.4 2.5 -1.4 2.2Z"
      fill="#f4ddb0"
      stroke="#b8976b"
      stroke-width=".7"
    />{/if}
{/snippet}
{#snippet bay()}
  <path
    d="M-12 2 Q-6 -6 5 -5 L13 -5 Q10 2 3 5 Q-5 7 -12 2Z"
    fill="#83915a"
    stroke="#506543"
    stroke-width="1.4"
  /><path
    d="M-14 3 Q-2 2 10 -4 M1 0 l0 -3 m4 1 4 0"
    stroke="#d5d69c"
    stroke-width="1"
    fill="none"
  />
{/snippet}
{#snippet contents(sieveFill = false)}
  {#each vegetables as v (v.i)}
    {#if v.kind !== "carrot" || step >= 5}
      {@const drop = sieveFill ? 1 : vegDrop(v.kind, v.i)}
      {@const shift =
        step === 6 || step === 7 || step === 10
          ? Math.sin(2 * Math.PI * part(p, 0.44, 0.92)) * 3
          : 0}
      <g
        transform="translate({mix(
          112 + (v.x - 160) * 0.45,
          v.x + shift,
          drop,
        )} {mix(53 + (v.y - 113) * 0.55, v.y, drop * drop)}) rotate({v.a *
          drop})"
        opacity={sieveFill ? 1 : 1 - 0.49 * stock}
        >{@render veg(v.kind, soft, curry)}</g
      >
    {/if}
  {/each}
{/snippet}
{#snippet simmer(strength: number, y: number)}
  {#if strength > 0}{#each bubbles as point, i (point)}{@const cycle =
        (p * 4 + i * 0.187) % 1}<ellipse
        cx={160 + point[0]}
        cy={y + point[1] - 2 * cycle}
        rx={(1.1 + 3.1 * cycle) * strength}
        ry={(1 + 1.6 * cycle) * strength}
        fill="none"
        stroke="#f1cd91"
        stroke-width="1.4"
        opacity={1 - cycle * 0.8}
      />{/each}{/if}
{/snippet}
{#snippet powder(x: number, color: string, t: number)}
  {#if t < 1}<g
      transform="translate({x + 65 * ease(t, 0.78, 1)} {56 -
        32 * ease(t, 0.78, 1)}) rotate({22 * ease(t, 0.15, 0.46)}) scale(.79)"
      opacity={1 - ease(t, 0.78, 1)}
      >{@render spoon()}
      <path
        d="M-13 0 q3 -11 11 -9 q6 -5 11 2 q-3 6 -22 7Z"
        fill={color}
        stroke-width=".9"
        opacity={1 - ease(t, 0.27, 0.54)}
      /></g
    >{/if}
  {#each specks as s (s.i)}{@const d = part(
      t,
      0.25 + s.i * 0.009,
      0.44 + s.i * 0.01,
    )}{#if d > 0}<ellipse
        cx={x + s.dx * 0.55 * d}
        cy={mix(55, 112 + s.dy, d * d)}
        rx="2.3"
        ry="1.5"
        fill={color}
        stroke="none"
        opacity={1 - ease(t, 0.62, 0.97)}
      />{/if}{/each}
{/snippet}
{#snippet jug(t: number)}
  {@const tip = ease(t, 0.02, 0.22) - ease(t, 0.57, 0.81)}
  <g transform="translate(127 60) rotate({35 * tip})"
    ><path
      d="M-36 -29 h28 l8 7 H4 l-4 8 -4 22 q-11 5 -27 -1Z"
      fill="#d3e2d9"
    /><path
      d="M-35 -22 q-17 -5 -16 8 q1 10 18 10"
      fill="none"
      stroke="#87a6a4"
      stroke-width="4"
    /><path
      d="M-32 -12 q15 3 27 -1 l-3 17 -21 0Z"
      fill="#c69751"
      stroke="none"
    /><path d="M-12 -6 h5 m-5 7 h4" stroke="#718b89" stroke-width="1.2" /></g
  >
  {#if t > 0.16 && t < 0.67}<path
      d="M{127 + 13 * tip} {40 + 5 * tip} Q151 58 154 112"
      stroke="#d8ad67"
      fill="none"
      stroke-width={5 * (ease(t, 0.16, 0.23) - ease(t, 0.55, 0.67))}
    />{/if}
{/snippet}
{#if step < 11}
  <g transform="translate(160 166) scale(.87 .83)">{@render burner(true)}</g>
  <SoupVessel fill="#816f5d" />
  {@const oil = step === 4 ? ease(p, 0.05, 0.22) : 1}
  <ellipse
    cx="160"
    cy="113"
    rx={56 * Math.sqrt(oil)}
    ry={12 * oil}
    fill="#c6a755"
    stroke="none"
  />
  {#if curry > 0}<ellipse
      cx="160"
      cy="113"
      rx="56"
      ry="12"
      fill="#bd8739"
      opacity={curry}
      stroke="none"
    />{/if}
  {#if stock > 0}<ellipse
      cx="160"
      cy={mix(113, 111, stock) + 2 * reduced}
      rx={mix(49, 60, stock) - 4 * reduced}
      ry={mix(11, 14, stock) - 2 * reduced}
      fill={sauceColor}
      stroke="#945e34"
      stroke-width="1"
      opacity={stock}
    />{/if}
  {#if step === 4 || step === 5}
    {@const leave = ease(p, 0.53, 0.67)}
    {#if leave < 1}<g
        transform="translate({112 - 125 * leave} {54 - 25 * leave}) rotate({15 *
          ease(p, 0.1, 0.33)}) scale(.54 .39)">{@render bowl()}</g
      >{/if}
  {/if}
  {@render contents()}
  {#if step === 4}{@render oilBottle(p * 1.72)}{/if}
  {#if step === 6}{@render powder(
      136,
      "#f4e3bf",
      part(p, 0, 0.54),
    )}{#if p > 0.2}{@render powder(
        172,
        "#b88127",
        part(p, 0.2, 0.77),
      )}{/if}{/if}
  {#if step === 7}
    {#if p < 0.85}<g opacity={1 - ease(p, 0.77, 0.85)}
        >{@render jug(p < 0.45 ? part(p, 0, 0.43) : part(p, 0.45, 0.87))}</g
      >{/if}
    {@const w = part(p, 0.1, 0.91)}<g
      opacity={1 - ease(p, 0.9, 0.98)}
      transform="translate({171 + 13 * Math.sin(w * 9 * Math.PI)} {113 +
        3 * Math.sin(w * 18 * Math.PI) -
        30 * ease(p, 0.91, 0.98)}) rotate(19) scale(.72)"><BalloonWhisk /></g
    >
  {:else if step === 8}
    {#each ["#c58734", "#633c28"] as color, i (color)}{@const t = part(
        p,
        i * 0.2,
        i * 0.2 + 0.37,
      )}
      {#if t < 1 && p >= i * 0.2}<g
          transform="translate({136 + i * 30} {62 -
            24 * ease(t, 0.77, 1)}) rotate({20 *
            ease(t, 0.13, 0.35)}) scale(.7)"
          opacity={1 - ease(t, 0.77, 1)}
          >{@render spoon()}<ellipse
            rx={8 * (1 - ease(t, 0.22, 0.66))}
            ry="3"
            cy="-2"
            fill={color}
            stroke="none"
          /></g
        >{/if}
      {#if t > 0.18 && t < 0.71}<path
          d="M{133 + i * 30} 62 q-4 18 3 49"
          stroke={color}
          stroke-width={4 * (ease(t, 0.18, 0.28) - ease(t, 0.59, 0.71))}
          fill="none"
        />{/if}
    {/each}
  {/if}
  {#if step >= 8}{@const d = step === 8 ? ease(p, 0.38, 0.55) : 1}<g
      transform="translate({mix(218, 182, d)} {mix(
        69,
        111,
        d * d,
      )}) rotate({-17 + 34 * d})">{@render bay()}</g
    >{/if}
  {#if step === 8}{@render simmer(
      ease(p, 0.67, 0.95),
      111,
    )}{:else if step >= 9}{@render simmer(
      step === 9 ? 1 - 0.56 * ease(p, 0, 0.34) : 0.44,
      112,
    )}{/if}
  {#if step === 10}{@render powder(149, "#86603b", part(p, 0, 0.7))}{/if}
  {#if [4, 5, 6, 8, 10].includes(step)}
    {@const t = part(p, step === 8 ? 0.54 : step === 10 ? 0.43 : 0.47, 0.96)}
    {#if t > 0 && t < 1}<g opacity={ease(t, 0, 0.12) - ease(t, 0.87, 1)}
        ><WoodenSpoon
          x={158 + 28 * Math.sin(t * 4 * Math.PI)}
          y={113 +
            5 * Math.sin(t * 8 * Math.PI) -
            24 * (1 - ease(t, 0, 0.12) + ease(t, 0.87, 1))}
          angle={24 + 7 * Math.sin(t * 4 * Math.PI)}
        /></g
      >{/if}
  {/if}
  {#if step === 9}
    {@const lift = ease(p, 0.52, 0.79)}
    <g
      transform="translate({163 + 20 * lift} {111 -
        42 * lift}) rotate(-8) scale(.77)"
      opacity={ease(p, 0.36, 0.53)}
      >{@render spoon()}<ellipse
        rx="11"
        ry="5"
        transform="rotate(-20)"
        fill={sauceColor}
        stroke="none"
      /><path
        d="M-8 2 q-2 8 3 6 q2 -3 0 -7"
        fill={sauceColor}
        stroke="none"
      /></g
    >
    <g opacity={ease(p, 0.06, 0.36)}>{@render steam(141, 90, p)}</g>
  {/if}
{:else}
  <!-- Pivot the full pot about its lip. The sieve traps the solids; only liquid reaches the lower pot. -->
  {@const tilt = ease(p, 0.08, 0.28) - ease(p, 0.57, 0.74)}{@const drain = ease(
    p,
    0.2,
    0.68,
  )}{@const away = ease(p, 0.66, 0.85)}{@const carry = ease(p, 0.73, 0.96)}
  <g transform="translate(191 173) scale(.83 .68)">{@render burner(true)}</g>
  <g transform="translate(44 21) scale(.92)"
    ><SoupVessel fill="#8a7965" /><ellipse
      cx="160"
      cy="113"
      rx={56 * Math.sqrt(drain)}
      ry={12 * drain}
      fill={sauceColor}
      stroke="none"
    /></g
  >
  <g transform="translate({190 + 91 * carry} {91 - 34 * carry}) scale(.65)"
    >{@render sieve()}
    {#each vegetables as v (v.i)}{@const fall = ease(
        p,
        0.19 + 0.006 * v.i,
        0.32 + 0.007 * v.i,
      )}{#if fall > 0}<g
          transform="translate({(v.x - 160) * 0.78 * fall} {mix(
            -54,
            (v.y - 113) * 0.57,
            fall * fall,
          )}) rotate({v.a})">{@render veg(v.kind, 1, 1)}</g
        >{/if}{/each}
    {#if drain > 0.1}<g
        transform="translate(-5 {-29 * (1 - drain)}) rotate(-19)"
        >{@render bay()}</g
      >{/if}
  </g>
  {#if p > 0.2 && p < 0.72}<path
      d="M190 113 q-.8 9 -1 13"
      fill="none"
      stroke={sauceColor}
      stroke-width={5 * (ease(p, 0.2, 0.27) - ease(p, 0.64, 0.72))}
    />{/if}
  {#if away < 1}<g
      transform="translate({162 - 180 * away} {60 - 19 * away}) rotate({38 *
        tilt}) scale(.66) translate(-225 -112)"
    >
      <SoupVessel fill="#8b7056" /><g opacity={1 - drain}
        ><ellipse
          cx="160"
          cy="112"
          rx="57"
          ry="14"
          fill={sauceColor}
        />{@render contents(true)}<g transform="translate(182 111)"
          >{@render bay()}</g
        ></g
      >
    </g>{/if}
  {#if p > 0.17 && p < 0.67}<path
      d="M162 60 q16 4 25 29"
      stroke={sauceColor}
      fill="none"
      stroke-width={7 * (ease(p, 0.17, 0.26) - ease(p, 0.55, 0.67))}
    />{/if}
{/if}
