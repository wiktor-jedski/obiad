<svelte:options namespace="svg" />

<script lang="ts">
  import FavaFrittata from './FavaFrittata.svelte';
  import Skillet from './Skillet.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { pistoOil } from './PistoPan.svelte';
  import { sites, seasoning } from './MejadraKitchen.svelte';
  import { ease, mix, part, bowl, onionDie, ribbons, shred } from './ZucchiniKitchen.svelte';
  import { mince } from './CabbageRollFood.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { garlic } from './FalafelPitaFood.svelte';
  import { bite } from './StuffedPepperFood.svelte';
  import { steam } from './ChickenCouscousTools.svelte';

  let {step,progress:p}: {step:number;progress:number} = $props();
  const onions=sites(28), grains=sites(10), garlicBits=sites(18);
  const piles=[[89,121],[129,112],[162,127],[200,118]];
  const onionStir = $derived(step===10 ? part(p,.33,.92) : 1);
  const onionSoft = $derived(step===10 ? ease(p,.37,.9) : 1);
  const fold = $derived(step===13 ? part(p,.35,.92) : Number(step>13));
  const water = $derived(step===13 ? ease(p,.23,.49)*(.04+.96*(1-ease(p,.53,.98))) : step===14 ? .04*(1-ease(p,0,.4)) : 0);
</script>

{#snippet garlicPress(t: number)}
  {@const close = ease(t,.31,.59)-ease(t,.81,.99)}
  {@const drop = ease(t,.02,.28)}
  <g transform="translate(153 66) scale(.85)">
    <path d="M-23 -4 h40 l5 5 67 6 q7 2 4 7 l-4 2 -76 -9 -5 9 -23 -1 -6 -11Z" fill="#93a9ac" stroke="#425c62" />
    <path d="M-14 -7 h27 l-1 16 -22 1Z" fill="#c6d1ca" stroke="#62787a" />
    <path d="M-7 6 h2 m4 0 h2 m4 0 h2" stroke="#526a6d" />
    {#if close<1 && t<.58}<g transform="translate({-5+4*drop} {-30+24*drop}) scale({.59-.15*drop} {.59-.32*close})">{@render garlic()}</g>{/if}
    <g transform="rotate({-30*(1-close)} -22 -7)">
      <path d="M-21 -12 L-5 -14 L13 -9 L86 -5 Q94 -5 94 0 Q94 5 86 5 L11 -1 L-8 -5 L-22 -3Z" fill="#aebfc0" stroke="#52676b" />
      <path d="M-8 -8 L9 -7 L10 0 -9 -1Z" fill="#657e83" />
      <path d="M24 -5 l53 3" fill="none" stroke="#dde5dd" stroke-width="2" />
    </g>
    <circle cx="-22" cy="-7" r="4.3" fill="#d5ded8" stroke="#4b6367" />
    {#if close>0 && t<.74}<path d="M-8 12 q-3 {close*8} 1 {close*11} m4 {-close*10} q0 {close*5} -2 {close*9} m9 {-close*10} q1 {close*9} -2 {close*13}" fill="none" stroke="#e9d8a4" stroke-width="2.6" />{/if}
  </g>
{/snippet}

{#snippet stirring(t: number)}
  {#if t>0 && t<1}
    {@const theta = t*Math.PI*4}
    <g opacity={ease(t,0,.08)-ease(t,.91,1)}>
      <WoodenSpoon x={146+57*Math.sin(theta)} y={117+13*Math.cos(theta)-34*(1-ease(t,0,.1))-30*ease(t,.91,1)} angle={33+13*Math.sin(theta)} />
    </g>
  {/if}
{/snippet}

{#if step===9}
  <FavaFrittata step={9} progress={p} />
{:else}
  {@render burner(146,169,.8)}<Skillet metalHandle />
  <ellipse cx="146" cy="120" rx="90" ry="25" fill="#d5aa42" stroke="none" opacity={.15*onionStir} />
  {#if onionStir<1}<g opacity={1-onionStir}>{@render pistoOil(1)}</g>{/if}
  {#if water>0}
    <ellipse cx="147" cy="120" rx={82*Math.sqrt(water)} ry={24*Math.sqrt(water)} fill="#baaf78" stroke="#d5c695" opacity=".8" />
    {#each [-53,-29,7,48] as dx (dx)}<ellipse cx={146+dx*Math.sqrt(water)} cy={124+4*Math.sin(dx+p*12)} rx={4*water} ry={1.7*water} fill="none" stroke="#f2e7b5" stroke-width="1.2" />{/each}
  {/if}
  {#if step===10 && p<.58}
    <g transform="translate({75-87*ease(p,.42,.58)} {64-19*ease(p,.42,.58)}) rotate({19*ease(p,.01,.23)}) scale(.55)">{@render plate()}</g>
  {/if}
  {#each onions as s (s.i)}
    {@const f = step===10 ? ease(p,.035+.009*s.i,.19+.009*s.i) : 1}
    {@const push = Math.sin(onionStir*Math.PI*4+s.i*.8)*Math.sin(onionStir*Math.PI)}
    <g transform="translate({mix(77+28*s.x,146+79*s.x+5*push,f)} {mix(62+7*s.y,120+22*s.y+2*push,f*f)}) rotate({s.angle+26*onionSoft}) scale({.89-.18*onionSoft} {.9-.31*onionSoft})" opacity={1-.38*onionSoft}>{@render onionDie()}</g>
  {/each}
  {#if step===10}
    {@render stirring(onionStir)}
  {:else}
    {#each garlicBits as s (s.i)}
      {@const group = s.i<9?0:1}
      {@const t = step===11 ? part(p,.01,.72)*2-group : 1}
      {@const fly = ease(t,.49+(s.i%9)*.018,.66+(s.i%9)*.016)}
      {@const disperse = step===11 ? ease(p,.71,.96) : 1}
      {#if fly>0}<g transform="translate({mix(153+s.x*4,mix(146+s.x*18,146+s.x*67,disperse),fly)} {mix(82,119+s.y*17,fly*fly)}) rotate({s.angle}) scale(.77)">{@render bite('garlic')}</g>{/if}
    {/each}
    {#if step===11}
      {#if p<.77}<g opacity={1-ease(p,.71,.77)}>{@render garlicPress(p>=.72 ? 1 : (part(p,.01,.72)*2)%1)}</g>{/if}
      {@render stirring(part(p,.71,.98))}
    {:else}
      {#if step===12 && p<.45}<g transform="translate({83-104*ease(p,.29,.45)} {56-13*ease(p,.29,.45)}) rotate({14*ease(p,.01,.22)}) scale(.6)">{@render plate()}</g>{/if}
      {#each piles as pos,g (pos)}
        {@const drop = step===12 ? ease(p,.025+g*.039,.17+g*.04) : 1}
        {@const loosen = step===12 ? ease(p,.4+g*.124,.49+g*.124) : 1}
        {@const brown = step===12 ? ease(p,.31+g*.114,.6+g*.116) : 1}
        {#each grains as s (s.i)}
          {@const dx = mix((g-1.5)*12+s.x*6,pos[0]-83+s.x*mix(10,21,loosen),drop)}
          {@const dy = mix(s.y*4-2*(g%2),pos[1]-56+s.y*mix(5,15,loosen),drop*drop)}
          <g transform="translate({83+dx} {56+dy}) rotate({s.angle+g*15+38*loosen}) scale({.9-.04*loosen})">{@render mince(brown)}</g>
        {/each}
      {/each}
      {#if step===12 && p>.31 && p<.98}
        {@const work = part(p,.32,.816)*4}
        {@const index = Math.min(3,Math.floor(work))}
        {@const f = work-index}
        {@const across = ease(f,.65,1)}
        {@const tap = ease(f,.14,.62)-ease(f,.72,1)}
        {@const next = piles[Math.min(3,index+1)]}
        <g opacity={ease(p,.31,.38)-ease(p,.89,.98)}><WoodenSpoon x={mix(piles[index][0],next[0],across)} y={mix(piles[index][1],next[1],across)-19+20*tap-33*ease(p,.89,.98)} angle={25+12*tap} /></g>
      {/if}
      {#if step>=13}
        {#if step===13 && p<.56}<g transform="translate({77-97*ease(p,.37,.56)} {57-17*ease(p,.37,.56)}) rotate({19*ease(p,.02,.23)}) scale(.64 .54)">{@render bowl()}</g>{/if}
        {#each ribbons as r,j (r)}
          {@const drop = step===13 ? ease(p,.035+.0053*j,.14+.0053*j) : 1}
          {@const spread = ease(fold,.04,.86)}
          {@const push = 7*Math.sin(fold*4*Math.PI+j)*Math.sin(fold*Math.PI)}
          <g transform="translate({mix(78+.6*r.x,145+r.x*mix(.8,1.71,spread)+push,drop)} {mix(53+.55*r.y,119+r.y*mix(.5,1.6,spread)+3*Math.sin(j+fold*9)*Math.sin(fold*Math.PI),drop*drop)}) rotate({r.angle-13+31*spread}) scale({.69-.12*spread})">{@render shred(j)}</g>
        {/each}
        {#if step===13}{@render stirring(fold)}{/if}
        {#if step===14}{@render seasoning(p,true,1)}{/if}
      {/if}
    {/if}
  {/if}
  {#if step>=11 || p>.5}
    <g opacity={step===13 ? .2+.8*water : .38}>{@render steam(141,95,p)}</g>
  {/if}
{/if}
