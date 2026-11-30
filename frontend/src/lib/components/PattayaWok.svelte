<svelte:options namespace="svg" />

<script module lang="ts">
  import { burner, wok, bowl } from "./KitchenWok.svelte";
  import { oilBottle, thermometer } from "./ChickenCouscousTools.svelte";
  import { sites, strip } from "./MejadraKitchen.svelte";
  import { ease, part, mix, spoon } from "./ZucchiniKitchen.svelte";
  import { timer } from "./PadThai.svelte";
  import WoodenSpoon from "./WoodenSpoon.svelte";
  export { friedMound };

  const herbs = sites(26), filling = sites(40), grains = sites(74);
  const domeGrains = sites(44), domeFilling = sites(17);
  const saltAndPepper = sites(13);
  type Site = (typeof filling)[number];
  function morselType(i: number) {
    return ['chicken', 'pea', 'carrot', 'chilli', 'pea', 'scallion', 'chicken', 'pea', 'carrot'][i % 9];
  }
  function position(s: Site, radius: number, height: number, turns: number) {
    const c = Math.cos(turns), n = Math.sin(turns);
    return { x: 144 + radius * (s.x * c - s.y * n), y: 120 + height * (s.x * n + s.y * c) };
  }
  // Transfer from the actual tilted bowl surface, across its lip, and into the wok.
  function entry(s: Site, t: number, end: { x: number; y: number }) {
    const delay = (s.i % 7) * .029;
    const slide = ease(t, .11 + delay, .31 + delay);
    const fall = ease(t, .31 + delay, .59 + delay);
    const angle = 44 * ease(t, .045, .28) * Math.PI / 180;
    const x = mix(25 * s.x, 33, slide), y = mix(5.5 * s.y - 2, 0, slide);
    const startX = 84 + x * Math.cos(angle) - y * Math.sin(angle);
    const startY = 48 + x * Math.sin(angle) + y * Math.cos(angle);
    return { x: mix(startX, end.x, fall), y: mix(startY, end.y, fall * fall) };
  }
</script>

<script lang="ts">
  let { step, progress: p }: { step: number; progress: number } = $props();
  const oil = $derived(step === 6 ? ease(p, .15, .55) : 1);
  const toss = $derived(step === 9 ? part(p, .63, .97) : part(p, .42, step === 8 ? .78 : .96));
  const swing = $derived(Math.sin(toss * Math.PI * 4));
  const pouring = $derived(part(p, 0, step === 9 ? .34 : .63));
  const riceLand = $derived(ease(pouring, .42, .78));
  const seasoning = $derived(ease(p, .43, .58));
</script>

{#snippet bite(kind: string, cooked: number)}
  {#if kind === 'chicken'}
    <path d="M-7 0 Q-8 -4 -4 -6 L2 -7 Q7 -7 9 -3 L9 1 Q8 6 2 6 L-4 5Z" fill="hsl({mix(8, 34, cooked)} 49% {mix(74, 73, cooked)}%)" stroke="hsl({mix(7, 29, cooked)} 34% 45%)" stroke-width="1.3" />
    <path d="M-4 -1 q3 -4 9 -3 M-3 2 l5 -2" fill="none" stroke={cooked > .6 ? '#efcf9d' : '#f3c3b4'} stroke-width="1.2" />
  {:else if kind === 'pea'}
    <circle r="4.8" fill="#78a551" stroke="#49763f" stroke-width="1.15" />
    <path d="M-2.7 -.8 q.5 -2 2.4 -2.1" fill="none" stroke="#b9ce76" stroke-width="1.4" />
  {:else if kind === 'carrot'}
    <path d="M-5 -3 l3 -3 7 2 v7 l-4 2 -6 -2Z" fill="#e48b36" stroke="#ab612f" stroke-width="1.15" />
    <path d="M-4 -3 l3 -2 5 1 -3 2Z" fill="#f5ac51" stroke="none" />
  {:else}
    <path d="M-5 -2 Q-6 -5 -1 -5 L5 -3 Q7 0 4 4 L-3 3Z" fill={kind === 'chilli' ? '#c3563d' : '#75a265'} stroke={kind === 'chilli' ? '#944831' : '#527d4d'} stroke-width="1.15" />
    <ellipse cx="-3" cy="-.5" rx="2.6" ry="3.2" fill={kind === 'chilli' ? '#eaaa73' : '#b6cc94'} stroke="none" />
  {/if}
{/snippet}

{#snippet grain(s: Site, browned: number)}
  <path d="M-3.5 .4 Q-3.9 -1.2 -.3 -2 Q3.8 -2.1 3.8 -.5 Q3.6 1.2 .3 2 Q-2.8 2.4 -3.5 .4Z" transform="rotate({s.angle * 1.45})" fill="hsl({43 - 10 * browned} {46 + 18 * browned}% {88 - 20 * browned + (s.i % 3) * 2}%)" stroke="hsl({41 - 10 * browned} 40% {68 - 15 * browned}%)" stroke-width=".65" />
{/snippet}

{#snippet friedMound()}
  <path d="M-36 3 C-35 -7 -28 -15 -19 -20 Q-4 -28 12 -23 Q32 -18 37 2 Q36 10 5 12 Q-24 13 -36 6Z" fill="#d5a160" stroke="#9f713e" stroke-width="1.7" />
  {#each domeGrains as s (s.i)}
    <g transform="translate({31 * s.x} {-5 + 15 * s.y}) scale(.9)">{@render grain(s, 1)}</g>
  {/each}
  {#each domeFilling as s (s.i)}
    <g transform="translate({30 * s.x} {-5 + 13.8 * s.y}) rotate({s.angle}) scale(.61)">{@render bite(morselType(s.i), 1)}</g>
  {/each}
{/snippet}

{#snippet loadingBowl(t: number)}
  {@const leave = ease(t, .78, 1)}
  {#if leave < 1}<g transform="translate({84 - 57 * leave} {48 - 40 * leave}) rotate({44 * ease(t, .045, .28)}) scale(1.13)" opacity={1 - leave}>{@render bowl()}</g>{/if}
{/snippet}

{#snippet sauce(t: number, x: number, color: string)}
  {@const tilt = ease(t, .02, .22) - ease(t, .71, .91)}
  {@const radius = 30 * .69}
  {@const r = Math.PI * 48 * tilt / 180}
  {@const lipX = x + radius * Math.cos(r)}
  {@const lipY = 51 + radius * Math.sin(r)}
  {@const head = part(t, .18, .32)}
  {@const tail = part(t, .67, .78)}
  {#if t > 0 && t < 1}
    <g opacity={Math.min(ease(t, 0, .1), 1 - ease(t, .84, 1))}>
      {#if head > tail}<path d="M{lipX + 2 * tail} {mix(lipY, 116, tail)} L{lipX + 2 * head} {mix(lipY, 116, head)}" fill="none" stroke={color} stroke-width="3.6" />{/if}
      <g transform="translate({x} 51) rotate({48 * tilt}) scale(.69)">{@render bowl(color, 1 - ease(t, .16, .69))}</g>
    </g>
  {/if}
{/snippet}

{#snippet seasoningSpoon(t: number, x: number, dark: boolean)}
  {@const angle = -10 + 64 * ease(t, .09, .3)}
  {#if t > 0 && t < 1}
    <g opacity={Math.min(ease(t, 0, .12), 1 - ease(t, .84, 1))}>
      <g transform="translate({x} 64) rotate({angle}) scale(.66)">{@render spoon()}
        <ellipse rx={11 * (1 - ease(t, .21, .53))} ry={4 * (1 - ease(t, .21, .53))} fill={dark ? '#625249' : '#fbf7da'} stroke="none" />
      </g>
      {#each saltAndPepper as s (s.i)}
        {@const fall = part(t, .21 + (s.i % 5) * .045, .6 + (s.i % 5) * .045)}
        {#if fall > 0}<circle cx={x + 2 + s.x * (2 + 11 * fall)} cy={69 + 44 * fall * fall + 3 * s.y} r={dark ? 1.15 : 1.35} fill={dark ? '#514038' : '#fff3ce'} stroke="none" />{/if}
      {/each}
    </g>
  {/if}
{/snippet}

{@render burner(step === 6 ? .36 + .34 * oil : .7)}
<g transform="translate(144 120)">{@render wok(oil)}</g>
{#if step === 6}
  {@render oilBottle(p * .31)}
{:else}
  {#if step === 7}{@render loadingBowl(pouring)}{/if}
  {#each herbs as s (s.i)}
    {@const end = position(s, 69, 13, .57 * swing)}
    {@const at = step === 7 ? entry(s, pouring, end) : end}
    {@const brown = step === 7 ? ease(p, .48, .91) : 1}
    <g transform="translate({at.x} {at.y}) rotate({s.angle}) scale({s.i % 3 === 0 ? .51 : .85})">
      {#if s.i % 3 === 0}{@render strip(s.i, brown)}
      {:else}<path d="M-3 -2 l3 -1.5 3.6 2 -1.4 4 -4.4 -.8Z" fill={s.i % 3 === 1 ? `hsl(41 55% ${81 - brown * 26}%)` : '#668544'} stroke={s.i % 3 === 1 ? '#aa8959' : '#4e7347'} stroke-width="1" />{/if}
    </g>
  {/each}
  {#if step === 8}{@render loadingBowl(pouring)}{@render timer('2 min', part(p, .47, .8))}{/if}
  {#if step === 9}
    {@render loadingBowl(pouring)}
    {#if riceLand > 0}
      <g transform="translate({mix(122, 144, riceLand)} 119) scale({riceLand} {riceLand})">
        <path d="M-74 0 C-72 -12 -41 -22 -12 -23 Q29 -25 57 -13 Q76 -5 76 1 Q71 15 18 18 Q-40 20 -69 8Z" fill="hsl({44 - 13 * seasoning} 56% {85 - 19 * seasoning}%)" stroke="#b59b6b" stroke-width="1.4" />
      </g>
    {/if}
    {#each grains as s (s.i)}
      {@const end = position(s, 70, 18, .55 * swing)}
      {@const at = entry(s, pouring, { x: end.x, y: end.y - 2 })}
      <g transform="translate({at.x} {at.y})">{@render grain(s, seasoning)}</g>
    {/each}
  {/if}
  {#if step >= 8}
    {#each filling as s (s.i)}
      {@const end = position(s, 65, 14, .6 * swing)}
      {@const lift = step === 9 ? 6 * riceLand * (1 - s.x * s.x) : 0}
      {@const at = step === 8 ? entry(s, pouring, end) : end}
      <g transform="translate({at.x} {at.y - lift}) rotate({s.angle / 2}) scale({s.i === 0 ? 1.12 : .85})">{@render bite(morselType(s.i), step === 8 ? ease(p, .47, .8) : 1)}</g>
    {/each}
  {/if}
  {#if step === 9}
    {@render sauce(part(p, .30, .54), 103, '#b44f34')}
    {@render sauce(part(p, .34, .58), 167, '#8e643a')}
    {@render seasoningSpoon(part(p, .49, .72), 128, false)}
    {@render seasoningSpoon(part(p, .53, .76), 174, true)}
  {/if}
  {@const dip = ease(toss, 0, .09) - ease(toss, .88, 1)}
  {#if dip > 0}<g opacity={Math.min(dip * 4, 1)}><WoodenSpoon x={144 + 39 * swing} y={110 + 7 * Math.cos(toss * 4 * Math.PI) - 36 * (1 - dip)} angle={33 + 12 * swing} /></g>{/if}
  {#if step === 8}
    {@const target = position(filling[0], 65, 14, 0)}
    <g transform="translate({target.x - 171} {target.y - 134})">{@render thermometer(part(p, .5, .95))}</g>
  {/if}
{/if}
