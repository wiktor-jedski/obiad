<svelte:options namespace="svg" />

<script lang="ts">
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { shells, eggContents } from './CrackedEgg.svelte';
  import { board, bowl, spoon, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { ring } from './PorkGyozaFood.svelte';
  import { seasoning } from './PorkChopsInMustardCreamSauceFood.svelte';
  import { ribbon, ribbons } from './PotatoAndCarrotPancakesFood.svelte';

  let {step, progress: t}: {step: number; progress: number} = $props();
  const greens = sites(32);
  const grains = sites(28);
  const eggs = [[139,142],[175,133],[208,143]];
  const waves = $derived(step === 9 ? part(t,.33,.93) : 0);
  const theta = $derived(Math.PI*(1+4*waves));
  const blend = $derived(ease(waves,.04,.69));
  const scoopTime = $derived(step === 8 ? 4*part(t,.63,.985) : 4);
  const scoop = $derived(Math.min(3,Math.floor(scoopTime)));
  const local = $derived(scoopTime-scoop);
  const grainAmount = $derived((scoop+ease(local,.40,.73))/4);
  const pourGreens = $derived(step === 8 ? part(t,.01,.27) : 1);
</script>

{#snippet grainHeap(amount: number)}
  {#if amount > 0}
    <g transform="scale({Math.sqrt(amount)} {amount**.65})">
      <path d="M-23 2 Q-19 -.8 -16 -3 Q-10 -9 -6 -8 Q1 -14 5 -10 Q13 -9 16 -4 Q22 -2 23 2 Q14 6 1 5 Q-16 7 -23 2Z" fill="#ebce88" stroke="#b89b60" stroke-width="1" />
      {#each grains as s (s.i)}<ellipse cx={19*s.x} cy={5*s.y-2} rx="1" ry=".7" fill={s.i%3 ? '#c8a562' : '#ffebae'} stroke="none" />{/each}
    </g>
  {/if}
{/snippet}

{#snippet grainJar(corn: boolean)}
  <path d="M-17 0 Q-16 21 -10 25 Q0 29 10 25 Q16 22 17 0Z" fill={corn ? '#dba74f' : '#ccaf77'} stroke="#8d734d" stroke-width="1.5" />
  <ellipse rx="17" ry="6" fill={corn ? '#f4c767' : '#eaca8b'} stroke="#92794d" stroke-width="1.4" />
  {#each grains as s (s.i)}<circle cx={14*s.x} cy={3.5*s.y} r=".77" stroke="none" fill={s.i%3 ? '#f9e3aa' : '#cda665'} />{/each}
  {#if corn}
    <g transform="translate(0 15) rotate(25)" stroke-width="1.1"><ellipse rx="4.6" ry="8.5" fill="#ffe097" stroke="#9b763d" /><path d="M-4 -1 h8 m-7 -4 h6 m-6 7 h6 M-1 -7 v13 m3 -12 v10" fill="none" stroke="#cf9b46"/><path d="M0 10 Q-7 7 -7 -1 Q-2 1 0 7 Q2 1 7 0 Q6 7 0 10Z" fill="#8ca55d" stroke="#788747"/></g>
  {:else}
    <g transform="translate(0 15) rotate(22)" fill="#ffe5a0" stroke="#9a7e48" stroke-width=".8"><path d="M0 10 v-17" fill="none" stroke-width="1.3"/>{#each [-4,0,4] as y (y)}<path d="M0 {y+1} q-5 -1 -5 -5 q4 0 5 5 m0 1 q0 -5 5 -6 q0 4 -5 6Z" />{/each}</g>
  {/if}
{/snippet}

<g transform="translate(177 145) scale(1.15 .91)">{@render bowl()}</g>
{#if blend>0}<path d="M103 142 Q108 130 134 129 Q149 122 173 125 Q201 122 225 128 Q249 129 253 140 Q255 148 225 153 Q175 160 135 153 Q108 152 103 142Z" fill="#ddbf78" stroke="#bf9e63" opacity={blend}/>{/if}
{#each ribbons as s (s.i)}
  {@const a = blend === 0 ? 0 : .62*waves*2*Math.PI}
  {@const x = s.x*Math.cos(a)-s.y*Math.sin(a)}
  {@const y = s.x*Math.sin(a)+s.y*Math.cos(a)}
  <g transform="translate({177+66*x} {142+11*y-(1-blend)*7*(1-x*x)}) rotate({s.angle+58*blend+9*Math.sin(theta)*blend}) scale({.86-.12*blend})">{@render ribbon(s.i)}</g>
{/each}

{#if step===8 && pourGreens<1}
  {@const tilt = ease(pourGreens,.04,.31)}
  {@const away = ease(pourGreens,.79,1)}
  <g transform="translate({134-67*away} {91-36*away}) rotate({5+25*tilt}) scale(.39 .31) translate(-273 -118)" opacity={1-away}>{@render board()}</g>
{/if}
{#each greens as s (s.i)}
  {@const at = .18+.009*s.i}
  {@const slide = ease(pourGreens,at-.14,at+.08)}
  {@const fall = part(pourGreens,at+.08,at+.39)}
  {@const angle = (5+25*ease(pourGreens,.04,.31))*Math.PI/180}
  {@const bx = (-45+25*s.x)*(1-slide)}
  {@const by = (s.y*9-1)*(1-slide)}
  {@const dx = mix(145+22*s.x,177+66*s.x,blend)}
  {@const dy = mix(138+6*s.y,141+11*s.y,blend)}
  <g transform="translate({mix(134+bx*Math.cos(angle)-by*Math.sin(angle),dx,fall)} {mix(91+bx*Math.sin(angle)+by*Math.cos(angle),dy,fall*fall)}) rotate({s.angle+49*blend}) scale(.84)">{@render ring(s.i)}</g>
{/each}

{#each eggs as xy,i (xy)}
  {@const phase = step===9 ? 1 : part(t,.235+i*.134,.235+(i+1)*.134)}
  {@const fall = ease(phase,.28,.66)}
  {@const broken = ease(waves,.03+.065*i,.13+.065*i)}
  {#if fall>0 && broken<1}
    <g transform="translate({xy[0]} {mix(66,xy[1],fall*fall)}) rotate({i*11-10}) scale({.49+.36*fall+.33*broken} {.69+.7*Math.sin(Math.PI*fall)-.4*broken})" opacity={1-broken}>{@render eggContents()}</g>
  {/if}
  {#if phase>0 && phase<1}<g transform="translate({xy[0]} 55) scale(.8) translate(-179 -58)">{@render shells(phase)}</g>{/if}
  {#if broken>0 && blend<1}
    <path d="M-18 2 Q-7 -5 4 -.6 Q16 2 24 -4" transform="translate({xy[0]+3*Math.sin(theta)} {xy[1]})" fill="none" stroke="#edb644" stroke-width="3.8" opacity={broken*(1-blend)} />
  {/if}
{/each}
<g transform="translate(175 145)" opacity={1-blend}>{@render grainHeap(grainAmount)}</g>

{#if step===8 && t>=.62 && t<.995}
  {@const travel = ease(local,.04,.36)-ease(local,.76,1)}
  {@const tilt = ease(local,.34,.50)-ease(local,.73,.85)}
  {@const out = ease(t,.968,.995)}
  {@const height = Math.sin(Math.PI*travel)}
  <g opacity={ease(t,.62,.65)-out} transform="translate({-75*out} 0)">
    <g transform="translate(29 72) scale(.84)">{@render grainJar(true)}</g>
    <g transform="translate(69 80)">{@render grainJar(false)}</g>
  </g>
  <g transform="translate({mix(69,174,travel)} {mix(78,98,travel)-19*height}) rotate({-72*tilt}) scale(.83)" opacity={1-out}>
    {@render spoon()}<g transform="translate(0 -3) scale(.50 .55)">{@render grainHeap(1-ease(local,.4,.66))}</g>
  </g>
  {#each grains as s (s.i)}
    {@const at = .39+.006*s.i}
    {@const f = part(local,at,at+.21)}
    {#if f>0 && f<1}<ellipse cx={mix(174+3*s.x,177+15*s.x,f)} cy={mix(100,142+s.y*3,f*f)} rx="1.4" ry="1" fill={s.i%3 ? '#dfbd78' : '#f5dca2'} stroke="#bca16b" stroke-width=".5" />{/if}
  {/each}
{/if}

{#if step===9}
  <g opacity={1-blend}>{@render seasoning(part(t,.005,.185),'salt',151,140,41)}
    {#if t>=.145}{@render seasoning(part(t,.145,.33),'pepper',199,139,39)}{/if}
  </g>
  {#if blend>0}<g opacity={blend}>{#each grains as s (s.i)}<ellipse cx={177+63*s.x} cy={141+11*s.y} rx="1.2" ry=".8" fill={s.i%3 ? '#604e36' : '#f7e4b7'} stroke="none" />{/each}</g>{/if}
  {#if t>=.29 && t<.99}
    {@const contact = ease(t,.29,.37)-ease(t,.91,.985)}
    <g opacity={ease(t,.29,.335)-ease(t,.94,.99)}><WoodenSpoon x={177+44*Math.cos(theta)} y={140+7*Math.sin(theta)-36*(1-contact)} angle={22+17*Math.cos(theta)} /></g>
  {/if}
{/if}
