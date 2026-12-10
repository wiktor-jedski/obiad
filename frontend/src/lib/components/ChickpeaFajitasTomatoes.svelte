<svelte:options namespace="svg" />

<script lang="ts">
  import ChefKnife from "./ChefKnife.svelte";
  import { tomato } from "./RatatouilleFood.svelte";
  import {
    board,
    bowl,
    spoon,
    part,
    mix,
    ease,
  } from "./ZucchiniKitchen.svelte";
  let { progress: p }: { progress: number } = $props();
  const id = $props.id();
  const centers = [68, 127, 193, 252];
  const cells = [0, 1, 2];
  const xs = [-23, -7, 7, 23],
    ys = [-18, -5, 5, 18];
  const horizontal = $derived(2 * part(p, 0.5, 0.65));
  const vertical = $derived(8 * part(p, 0.655, 0.96));
</script>

{#snippet seeds()}
  {#each [-1, 1] as side (side)}<g transform="scale({side} 1)">
      <path
        d="M3 -6 Q10 -12 15 -7 Q18 -3 13 0 Q7 4 3 -6Z M3 3 Q7 1 11 2 Q12 6 6 8 Q3 8 3 3Z"
        fill="#d48548"
        stroke="none"
      />
      <path
        d="m8 -5 1.8 -.8 m1.7 2.8 1.8 -1 M6 5l1.5-.7"
        stroke="#f9d991"
        fill="none"
        stroke-width="1.7"
      />
    </g>{/each}
{/snippet}
{#snippet wall()}
  <path
    d="M-21 -1 C-21 -10 -12 -15 -3 -14 Q1 -12 6 -14 C16 -15 23 -6 21 3 Q20 13 9 15 Q2 18 -5 15 Q-17 16 -21 6Z"
    fill="#d7593e"
    stroke="#983d2c"
    stroke-width="1.5"
  />
  <path
    d="M-18 -1 Q-18 -11 -7 -12 Q-2 -13 1 -10 Q6 -13 12 -11 Q20 -7 18 2 Q16 10 5 11 Q-6 14 -14 7Z"
    fill="#f18c65"
    stroke="#efad78"
    stroke-width="1.3"
  />
  <path
    d="M-17 0 Q-16 -9 -7 -9 Q-2 -9 -2 -5 Q-2 2 -8 6 Q-15 9 -17 0Z M2 -4 Q4 -10 12 -8 Q19 -6 15 1 Q13 5 7 6 Q1 8 2 -4Z"
    fill="#bf563d"
    stroke="#d9724f"
    stroke-width="1.2"
  />
  <path
    d="M-13 9q5 3 9 2 M5 10q5-1 7-3"
    fill="none"
    stroke="#ffd095"
    stroke-width="1.3"
  />
{/snippet}

{@render board()}
<defs
  ><g id="{id}-tom" transform="scale(.93 1.03)">{@render tomato(0)}</g><g
    id="{id}-wall">{@render wall()}</g
  ></defs
>
<g transform="translate(266 57) scale(.47 .41)">{@render bowl()}</g>
{#each centers as cx, i (cx)}
  {@const pair = Math.floor(i / 2)}
  {@const side = i % 2 ? 1 : -1}
  {@const mid = (centers[pair * 2] + centers[pair * 2 + 1]) / 2}
  {@const cut = 2 * part(p, 0.005, 0.19) - pair}
  {@const open = ease(cut, 0.53, 0.94)}
  {@const scoop = 4 * part(p, 0.195, 0.49) - i}
  {@const lifted = ease(scoop, 0.36, 0.78)}
  {@const toDish = ease(scoop, 0.76, 0.92)}
  {#if open < 1}
    <clipPath id="{id}-cut{i}"
      ><rect
        x={side === 1 ? 0 : -35}
        y="-30"
        width="35"
        height="59"
      /></clipPath
    >
    <g
      transform="translate({mid + (cx - mid) * open} 126) scale({1 -
        0.93 * open} 1)"
      opacity={1 - open}
      ><use href="#{id}-tom" clip-path="url(#{id}-cut{i})" /></g
    >
  {/if}
  {#if open > 0}
    <g
      transform="translate({mix(mid, cx, open)} 126) scale({open} {1 +
        0.03 * open})"
    >
      {#each cells as r (r)}
        <!-- The tear opens at the time the traveling blade exits this wall. -->
        {@const at = 0.1 + (0.66 * (284 - cx + 21)) / 251}
        {@const top = ease(horizontal, at, at + 0.1)}
        {@const bottom = ease(horizontal, 1 + at, 1.1 + at)}
        {@const dy = r === 0 ? -3.5 * top : r === 2 ? 3.5 * bottom : 0}
        {@const hit = 0.12 + (0.48 * (31 + ys[r + 1] + dy)) / 59}
        {@const left = ease(vertical, i * 2 + hit, i * 2 + hit + 0.21)}
        {@const right = ease(vertical, i * 2 + 1 + hit, i * 2 + 1 + hit + 0.21)}
        {#each cells as c (c)}
          {@const dx = c === 0 ? -7 * left : c === 2 ? 7 * right : 0}
          {@const free = c === 0 ? left : right}
          {@const stagger = (((r + i) % 3) - 1) * 3.6}
          {@const lift = (r - 1) * 4 + (((c + 2 * i) % 3) - 1) * 2.8}
          {@const turn = (((i * 3 + r * 5 + c * 2) % 7) - 3) * 7}
          <clipPath id="{id}-cell{i}{r}{c}"
            ><rect
              x={xs[c]}
              y={ys[r]}
              width={xs[c + 1] - xs[c]}
              height={ys[r + 1] - ys[r]}
            /></clipPath
          >
          <g
            transform="translate({dx + stagger * free} {dy +
              lift * free}) rotate({turn * free} {(xs[c] + xs[c + 1]) / 2} {(ys[
              r
            ] +
              ys[r + 1]) /
              2})"
          >
            {#if free > 0}<g
                transform="translate({free} {3.3 * free})"
                style:filter="brightness(.71)"
                ><use
                  href="#{id}-wall"
                  clip-path="url(#{id}-cell{i}{r}{c})"
                /></g
              >{/if}
            <use href="#{id}-wall" clip-path="url(#{id}-cell{i}{r}{c})" />
          </g>
        {/each}
      {/each}
      {#if scoop <= 0.36}{@render seeds()}{/if}
    </g>
  {/if}
  {#if scoop >= 0.82}
    <g
      transform="translate({mix(cx, 266 + (i - 1.5) * 7, lifted)} {mix(
        126,
        55,
        lifted,
      ) -
        19 * Math.sin(Math.PI * lifted) +
        3 * toDish}) scale({mix(1, 0.34, lifted)} {mix(1, 0.4, lifted)})"
      >{@render seeds()}</g
    >
  {/if}
{/each}
{#if p < 0.195}
  {@const t = 2 * part(p, 0.005, 0.19)}
  {@const k = Math.min(1, Math.floor(t))}
  {@const f = t - k}
  {@const hit = ease(f, 0.04, 0.53) - ease(f, 0.59, 0.83)}
  <g opacity={1 - ease(p, 0.174, 0.195)}
    ><ChefKnife
      transform="translate({97.5 + 125 * (k + (1 - k) * ease(f, 0.83, 1))} {88 +
        62 * hit}) rotate(-104) scale(.70) translate(48 22)"
    /></g
  >
{:else if p < 0.5}
  {@const t = 4 * part(p, 0.195, 0.49)}
  {@const k = Math.min(3, Math.floor(t))}
  {@const f = t - k}
  {@const lift = ease(f, 0.36, 0.78)}
  {@const dip = ease(f, 0.03, 0.35)}
  {@const next = ease(f, 0.82, 1)}
  <g
    transform="translate({mix(
      mix(centers[k] + 9 * (1 - dip), 266 + (k - 1.5) * 7, lift),
      centers[Math.min(k + 1, 3)] + 9,
      next,
    )} {mix(
      mix(108 + 20 * dip, 58, lift) - 19 * Math.sin(Math.PI * lift),
      108,
      next,
    )}) rotate({-11 + 16 * lift}) scale(.72)"
    opacity={1 - ease(p, 0.479, 0.5)}
    >{@render spoon()}
    {#if f > 0.36 && f < 0.82}<g transform="translate(-1 -2) scale(.56 .34)"
        >{@render seeds()}</g
      >{/if}
  </g>
{:else if p < 0.653}
  {@const k = Math.min(1, Math.floor(horizontal))}
  {@const f = horizontal - k}
  {@const reset = ease(f, 0.8, 1)}
  <ChefKnife
    transform="translate({mix(
      mix(284, 33, part(f, 0.1, 0.76)),
      284,
      reset,
    )} {126 +
      ys[k + 1] -
      15 * (1 - ease(f, 0, 0.1)) -
      22 * Math.sin(Math.PI * reset)}) rotate(-16) scale(.58) translate(48 22)"
  />
{:else if p < 0.994}
  {@const k = Math.min(7, Math.floor(vertical))}
  {@const f = vertical - k}
  {@const next = Math.min(7, k + 1)}
  {@const x = centers[Math.floor(k / 2)] + xs[(k % 2) + 1]}
  {@const nx = centers[Math.floor(next / 2)] + xs[(next % 2) + 1]}
  {@const tip = part(f, 0.12, 0.6) - ease(f, 0.65, 0.87)}
  <g opacity={1 - ease(p, 0.96, 0.994)}
    ><ChefKnife
      transform="translate({mix(x, nx, ease(f, 0.83, 1))} {95 +
        59 * tip}) rotate(-105) scale(.58) translate(48 22)"
    /></g
  >
{/if}
