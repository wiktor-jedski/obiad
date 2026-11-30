<svelte:options namespace="svg" />

<script module lang="ts">
  // In each view, the front two patties are drawn after the back two.
  const boardSites = [[104, 100], [211, 100], [211, 140], [104, 140]] as const;
  const panSites = [[109, 105], [181, 105], [105, 129], [179, 130]] as const;
  const platterSites = [[159, 111], [228, 111], [157, 138], [230, 138]] as const;
  const pepperGrains = [[-18, -5], [6, 3], [16, -6], [-8, -9], [25, 1], [-12, 4], [3, -5], [-27, 0]] as const;
  const panSize = 0.78;
  const landing = (i: number) => 0.39 + 0.077 * i;
</script>

<script lang="ts">
  import { board, ease, mix, part } from "./ZucchiniKitchen.svelte";
  import { spatula } from "./ZucchiniFrying.svelte";
  import { shaker } from "./KatsuCoating.svelte";
  import { steam, thermometer } from "./ChickenCouscousTools.svelte";
  import { burner } from "./CarbonaraFood.svelte";
  import { timer } from "./PadThai.svelte";
  import { plate } from "./PierogiFood.svelte";
  import Skillet from "./Skillet.svelte";

  let { step, progress: p }: { step: number; progress: number } = $props();
</script>

{#snippet patty(flat: number, sear: number, crust: boolean, pepper = 1)}
  <!-- Flatten about the base of the portion so the mince never sinks through the board. -->
  <g transform="translate(0 16) scale({mix(0.61, 1, flat)} {mix(1.65, 1, flat)}) translate(0 -16)">
    <path d="M-40 -2 q1 -6 9 -9 q11 -7 33 -6 q21 -1 32 7 q8 4 7 11 l-1 6 q-1 5 -9 7 l-6 2 -7 1 -6 2 -8 -1 -7 1 -7 -2 -8 0 -7 -3 -7 -2 q-8 -3 -8 -8Z" fill="#b8645d" />
    <path d="M-40 -2 q1 -6 9 -9 q11 -7 33 -6 q21 -1 32 7 q8 4 7 11 l-1 6 q-1 5 -9 7 l-6 2 -7 1 -6 2 -8 -1 -7 1 -7 -2 -8 0 -7 -3 -7 -2 q-8 -3 -8 -8Z" fill="#734432" opacity={sear} />
    <path d="M-39 -2 q-1 -5 7 -8 l5 -2 6 -1 q5 -4 13 -3 l7 -2 9 1 q6 -1 11 2 l8 1 4 3 q9 2 10 8 l-1 6 -6 3 -5 1 -5 3 -6 0 -7 2 -7 -1 -5 1 -6 -2 -7 0 -5 -2 -7 -1 -5 -3Z" fill={crust ? "#9a6546" : "#d9857a"} />
    {#if crust}
      <path d="M-31 -5 q5 -5 12 -5 l8 2 -5 3 -11 2Z M1 -12 q11 -2 18 2 l-4 3 -10 -1Z M16 -2 q9 -4 16 0 l-5 4 -11 2Z M-17 4 q7 -5 15 -2 l5 4 -10 3Z" fill="#67432e" stroke="none" />
      <path d="M-33 0 l5 2 m17 -13 5 -1 m13 14 4 -1 m14 -8 3 2" stroke="#c49467" stroke-width="2.3" />
    {:else}
      <g fill="none" stroke-width="2.2">
        <path d="M-34 -2 q3 -4 8 -3 t9 -2 m-4 -5 q5 -2 9 -1 t9 -1 m4 6 q5 -3 9 -1 t12 1 M-22 4 q6 -4 11 -1 t9 0 m8 4 q4 -4 9 -3 t9 -3" stroke="#ab655e" />
        <path d="M-29 -6 l6 -2 m11 0 q4 -2 8 -1 m17 -4 5 1 M-27 1 l4 -1 m23 -4 6 -1 m-15 9 5 1 m23 -4 4 -2" stroke="#f3bbab" />
      </g>
    {/if}
    <path d="M-33 6 l3 2 m9 2 4 2 m6 1 3 1 m13 0 4 -1 m10 -1 3 -2 m10 -3 2 -2" fill="none" stroke={crust ? "#51362b" : "#92594e"} stroke-width="1.7" />
    {#each pepperGrains as grain, i (grain)}
      {#if pepper >= landing(i)}
        <ellipse cx={grain[0]} cy={grain[1]} rx="1.4" ry="0.95" fill="#433b31" stroke="none" />
      {/if}
    {/each}
  </g>
{/snippet}

{#snippet press()}
  <path d="M-36 -3 a36 9 0 0 1 72 0 v5 a36 9 0 0 1 -72 0Z" fill="#a6b0a9" />
  <ellipse cy="-3" rx="36" ry="9" fill="#d9ded1" />
  <path d="M-13 -4 v-14 h6 v14 m17 0 v-15 h6 v15" fill="#8b9390" />
  <rect x="-20" y="-24" width="42" height="10" rx="5" fill="#ad754d" />
  <path d="M-14 -21 h24" fill="none" stroke="#dab38a" stroke-width="1.4" />
{/snippet}

{#snippet pepperPass(x: number, y: number, t: number)}
  {#if t > 0 && t < 1}
    <g transform="translate(0 {y - 123})" opacity={ease(t, 0, 0.07) - ease(t, 0.75, 0.95)}>
      {@render shaker(x, true, t)}
    </g>
    {#each pepperGrains as grain, i (grain)}
      {@const fall = part(t, landing(i) - 0.32, landing(i))}
      {#if fall > 0 && fall < 1}
        <circle cx={x + mix(5 * Math.sin((landing(i) - 0.32) * 7 * Math.PI), grain[0], fall)} cy={y + mix(-59, grain[1], fall * fall)} r="1.3" fill="#4c4034" stroke="none" />
      {/if}
    {/each}
  {/if}
{/snippet}

{#snippet hotSkillet()}
  {@render burner(146, 174, 0.74)}
  <Skillet />
{/snippet}

{#snippet sizzle(x: number, y: number, t: number)}
  <!-- Small pools of rendered beef fat form at the contact edge. -->
  <g transform="translate({x} {y})" fill="none" stroke="#e8cb9b" stroke-width="1.3" opacity={ease(t, 0, 0.3) * 0.84}>
    <path d="M-31 6 q1 6 13 8 m25 1 q9 0 16 -4" />
    {#each [-27, 2, 20] as dx, i (dx)}
      {@const bubble = (t * 3 + i * 0.27) % 1}
      <ellipse cx={dx} cy={i === 0 ? 10 : 14} rx={1 + 1.6 * bubble} ry={0.7 + 0.9 * bubble} opacity={1 - bubble} />
    {/each}
  </g>
{/snippet}

{#snippet onTurner(x: number, y: number, size: number, withdraw: number)}
  {#if withdraw < 1}
    <g transform="translate({x + 5 * size + 57 * withdraw} {y + 6 * size - 13 * withdraw}) scale({size})" opacity={1 - ease(withdraw, 0.65, 1)}>
      {@render spatula()}
    </g>
  {/if}
{/snippet}

{#snippet bottomBun()}
  <path d="M-46 0 q0 13 11 18 q35 12 70 -1 q11 -4 11 -17Z" fill="#d59850" />
  <path d="M-37 12 q24 11 55 5" fill="none" stroke="#f1c782" />
  <ellipse rx="46" ry="13" fill="#f5dca2" />
  <path d="M-34 -3 l2 1 m7 5 3 0 m8 -10 4 1 m9 8 3 -1 m9 -6 4 -1 m10 7 3 -1" stroke="#d5b577" />
{/snippet}

{#snippet topBun()}
  <path d="M-47 0 q0 -15 12 -26 q12 -11 35 -12 q24 0 36 13 q10 10 11 25 q-1 8 -15 11 q-29 8 -62 1 q-16 -4 -17 -12Z" fill="#d99a51" />
  <path d="M-45 0 q20 10 44 10 q28 0 46 -9 l-3 6 q-15 11 -48 9 q-32 -1 -39 -10Z" fill="#f2cc8b" stroke="#b5824a" stroke-width="1.4" />
  <path d="M-30 -18 q8 -11 22 -12 m7 -1 5 0" stroke="#f2c483" stroke-width="3.5" fill="none" />
{/snippet}

<g stroke="#42382e" stroke-width="2.1" stroke-linejoin="round" stroke-linecap="round">
  {#if step === 1}
    {@render board()}
    {@const separate = ease(p, 0.025, 0.18)}
    {@const travel = part(p, 0.18, 0.95) * 4}
    {#each boardSites as site, i (site)}
      {@const flat = ease(travel - i, 0.24, 0.53)}
      <g transform="translate({mix(157 + (site[0] - 157) * 0.41, site[0], separate)} {mix(121 + (site[1] - 121) * 0.56, site[1], separate)})">
        {@render patty(flat, 0, false, 0)}
      </g>
    {/each}
    {@const i = Math.min(3, Math.floor(travel))}
    {@const local = travel - i}
    {@const shift = ease(local, 0.69, 0.99)}
    {@const down = ease(local, 0, 0.24) - ease(local, 0.54, 0.71)}
    {@const here = boardSites[i]}
    {@const next = boardSites[Math.min(3, i + 1)]}
    <g transform="translate({mix(here[0], next[0], shift)} {mix(here[1], next[1], shift) - 54 + down * (31 + 18 * ease(local, 0.24, 0.53)) - 55 * ease(p, 0.91, 1)})" opacity={ease(p, 0.09, 0.18) - ease(p, 0.91, 1)}>
      {@render press()}
    </g>
  {:else if step === 2}
    {@render board()}
    {@const firstPass = part(p, 0, 0.31)}
    {@const secondPass = part(p, 0.65, 0.98)}
    {#each boardSites as site, i (site)}
      {#if i !== 3}
        <g transform="translate({site[0]} {site[1]})">{@render patty(1, 0, false)}</g>
      {:else}
        {@const turn = ease(p, 0.42, 0.55)}
        {@const lift = 20 * (ease(p, 0.375, 0.46) - ease(p, 0.52, 0.61))}
        {#if p > 0.3 && p < 0.65}
          {@render onTurner(site[0], site[1] - lift, 1, 1 - ease(p, 0.3, 0.375) + ease(p, 0.61, 0.65))}
        {/if}
        <g transform="translate({site[0]} {site[1] - lift}) scale(1 {Math.max(0.075, Math.abs(Math.cos(Math.PI * turn)))})">
          {@render patty(1, 0, false, turn < 0.5 ? firstPass : secondPass)}
        </g>
        {@render pepperPass(site[0], site[1], firstPass)}
        {@render pepperPass(site[0], site[1], secondPass)}
      {/if}
    {/each}
  {:else if step === 3}
    {@render hotSkillet()}
    {@render timer('4–5 min', ease(p, 0.37, 0.97))}
    {#each panSites as site, i (site)}
      {@const ontoPan = i === 3 ? ease(p, 0.03, 0.32) : 1}
      {@const x = site[0] + 58 * (1 - ontoPan)}
      {@const y = site[1] - 51 * (1 - ontoPan)}
      {@const fry = part(p, i === 3 ? 0.32 : 0.08, 0.95)}
      {@render sizzle(site[0], site[1], fry)}
      {#if i === 3}{@render onTurner(x, y, panSize, ease(p, 0.32, 0.49))}{/if}
      <g transform="translate({x} {y}) scale({panSize})">{@render patty(1, ease(fry), false)}</g>
    {/each}
  {:else if step === 4}
    {@render hotSkillet()}
    {@render timer('4–5 min', ease(p, 0.16, 0.98))}
    {#each panSites as site, i (site)}
      {@const local = part(p, 0, 0.81) * 4 - i}
      {@const turn = ease(local, 0.3, 0.71)}
      {@const lift = 27 * (ease(local, 0.22, 0.44) - ease(local, 0.62, 0.82))}
      {@render sizzle(site[0], site[1], 0.4 + p)}
      {#if local > 0 && local < 1}
        {@render onTurner(site[0], site[1] - lift, panSize, 1 - ease(local, 0, 0.22) + ease(local, 0.82, 1))}
      {/if}
      <g transform="translate({site[0]} {site[1] - lift}) scale({panSize} {panSize * Math.max(0.07, Math.abs(Math.cos(turn * Math.PI)))})">
        {@render patty(1, 1, turn >= 0.5)}
      </g>
    {/each}
  {:else if step === 5}
    {@render hotSkillet()}
    {#each panSites as site (site)}
      {@render sizzle(site[0], site[1], 0.6 + p)}
      <g transform="translate({site[0]} {site[1]}) scale({panSize})">{@render patty(1, 1, true)}</g>
    {/each}
    {@const check = Math.min(3.55, p * 3.95)}
    {@const index = Math.floor(check)}
    {@const local = check - index}
    {@const probe = ease(local, 0.015, 0.31) - (index === 3 ? 0 : ease(local, 0.62, 0.98))}
    {@const target = panSites[index]}
    <!-- Redraw the checked patty in front of the metal: the tip disappears inside the side wall. -->
    <g transform="translate({target[0]} {target[1] + 4}) rotate(24) scale(1.08) translate(-171 -134)">
      {@render thermometer(0.68 + 0.19 * probe, '71°C')}
    </g>
    <g transform="translate({target[0]} {target[1]}) scale({panSize})">{@render patty(1, 1, true)}</g>
  {:else if step === 6}
    <g transform="translate(-18 2) scale(0.61)"><Skillet /></g>
    <g transform="translate(194 131) scale(1.73 1.78)">{@render plate()}</g>
    {#each platterSites as site, i (site)}
      {@const over = i === 3 ? ease(p, 0.12, 0.45) : 1}
      {@const x = mix(71, site[0], over)}
      {@const y = mix(73, site[1], over) - (i === 3 ? 20 * (ease(p, 0.03, 0.14) - ease(p, 0.33, 0.45)) : 0)}
      {@const size = mix(0.55, 0.87, over)}
      {#if i === 3}{@render onTurner(x, y, size, ease(p, 0.45, 0.57))}{/if}
      <g transform="translate({x} {y}) scale({size})">{@render patty(1, 1, true)}</g>
    {/each}
    <g opacity={0.7 * (1 - ease(p, 0.48, 0.99))}>{@render steam(196, 99, p)}</g>
    <g transform="translate(212 2) scale(0.84)" opacity={ease(p, 0.44, 0.56)}>{@render timer('', ease(p, 0.49, 1))}</g>
  {:else if step === 7}
    <g transform="translate(67 104) scale(0.95 1.07)">{@render plate()}</g>
    {#each platterSites as site, i (site)}
      {#if i !== 3}
        <g transform="translate({67 + (site[0] - 194) * 0.63} {104 + (site[1] - 131) * 0.66}) scale(0.55)">{@render patty(1, 1, true)}</g>
      {/if}
    {/each}
    <g transform="translate(220 132) scale(1.43 1.78)">{@render plate()}</g>
    <g transform="translate(201 139)">{@render bottomBun()}</g>
    {@const carry = ease(p, 0.13, 0.5)}
    {@const last = platterSites[3]}
    {@const x = mix(67 + (last[0] - 194) * 0.63, 201, carry)}
    {@const y = mix(104 + (last[1] - 131) * 0.66, 126, carry) - 29 * (ease(p, 0.04, 0.17) - ease(p, 0.39, 0.5))}
    {@const size = mix(0.55, 1.12, carry)}
    {@render onTurner(x, y, size, ease(p, 0.5, 0.65))}
    <g transform="translate({x} {y}) scale({size})">{@render patty(1, 1, true)}</g>
    {@const close = ease(p, 0.66, 0.96)}
    {@const lift = ease(p, 0.63, 0.76) - ease(p, 0.82, 0.96)}
    <g transform="translate({mix(247, 201, close)} {mix(107, 117, close) - 27 * lift}) rotate({-9 * lift})">{@render topBun()}</g>
  {/if}
</g>
