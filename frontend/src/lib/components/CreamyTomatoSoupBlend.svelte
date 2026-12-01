<svelte:options namespace="svg" />
<script lang="ts">
  import StickBlender from './CannelloniWithPumpkinAndBechamelBlender.svelte';
  import { jug } from './AjiFood.svelte';
  import { steam } from './PierogiFood.svelte';
  import { soupBowl } from './MoroccanCarrotSoupFood.svelte';
  import { ease, mix, part } from './ZucchiniKitchen.svelte';
  import { stream } from './OssobucoFood.svelte';
  import { vessel, surface, vegetables, blended, chunks, morsel } from './CreamyTomatoSoupFood.svelte';
  let {progress:p}:{progress:number}=$props();
  const id=$props.id();
  const jugPieces=chunks.slice(0,12);
  const focus=$derived(ease(p,0,.045)-ease(p,.925,1));
  const across=$derived(ease(p,.405,.49));
</script>

{#snippet immersion(t:number)}
  {@const dip=ease(t,.06,.23)-ease(t,.86,.98)}
  {@const motor=part(t,.235,.865)}
  {@const spin=4*Math.PI*motor}
  {@const x=164+44*Math.sin(spin)}
  {@const y=91+29*dip+4*Math.cos(spin)}
  {@render vessel()}{@render surface(id+'-stick',`rgb(${196+4*motor} ${71+4*motor} ${44+5*motor})`,1)}
  {@render vegetables(1,1,motor,spin*.75)}
  {#if motor>0 && motor<1}<g transform="translate({x} 111)" opacity={Math.sin(Math.PI*motor)**.55} fill="none" stroke="#efa077">
    <path d="M-22 0q1 -6 21 -6t20 8q-8 7 -33 4t-4 -9" stroke-width="1.7"/>
    <path d="M-16 7q16 4 25 -.8" stroke-width="1.25"/>
  </g>{/if}
  <clipPath id="{id}-dip"><rect x="30" y="-30" width="254" height={142+3*Math.cos(spin)}/></clipPath>
  {#if t<.985}<g clip-path="url(#{id}-dip)" opacity={1-ease(t,.87,.985)}><g transform="translate({x} {y}) rotate({10+7*Math.cos(spin)}) scale(.91)"><StickBlender/></g></g>{/if}
{/snippet}

{#snippet countertop(t:number)}
  {@const cool=ease(t,.01,.14)}
  {@const watch=2*part(t,.15,.98)}
  {@const batch=Math.min(1,Math.floor(watch))}
  {@const f=watch-batch}
  {@const load=ease(f,.14,.31)}
  {@const intake=ease(f,.015,.14)-ease(f,.32,.41)}
  {@const cover=ease(f,.338,.42)-ease(f,.622,.71)}
  {@const run=ease(f,.426,.47)-ease(f,.593,.62)}
  {@const smooth=ease(f,.45,.605)}
  {@const swing=ease(f,.705,.806)-ease(f,.914,.99)}
  {@const pour=ease(f,.803,.904)}
  {@const jugLevel=.48*load*(1-pour)}
  {@const remain=1-(batch+load)/2}
  {@const amount=(batch+pour)/2}
  {@const px=mix(100,159,intake)}
  {@const py=mix(121,61,intake)-13*Math.sin(Math.PI*intake)}
  {@const tip=-56*swing}
  {@const jx=mix(194,242,swing)}
  {@const jy=mix(68,96,swing)-32*Math.sin(Math.PI*swing)}
  <g transform="translate({px} {py}) rotate({33*intake}) scale(.45) translate(-241 -110)">
    {@render vessel()}
    {#if remain>0}{@render surface(id+'-batch','#c4472c',remain)}<g opacity={Math.min(1,remain*2)}>{@render vegetables(1,remain)}</g>{/if}
    <g transform="translate(162 90) scale(1.7)">{@render steam(t,(1-.9*cool)*remain)}</g>
  </g>
  <g transform="translate(261 148) scale(.71 .84)">{@render soupBowl(id+'-batch-bowl',amount,blended)}</g>
  <g transform="translate(161 104) scale(.82)">
    <path d="M-27 37h55l13 35q2 9 -7 10h-70q-9 -1 -7 -10Z" fill="#7e9c98"/>
    <path d="M-38 70h75l-2 7h-72Z" fill="#556e6a" stroke="none"/>
    <circle cx="-2" cy="58" r="9" fill="#e2d9bf"/><path d="M-2 57l{run*4} -5" stroke="#58655f" stroke-width="2.4"/>
    <circle cx="21" cy="59" r="2.5" fill={run>.05?'#efc267':'#5d6e65'} stroke="none"/>
  </g>
  <g transform="translate({jx+run*Math.sin(t*280)*.6} {jy}) scale(-.82 .82) rotate({tip}) translate(40 45)">
    {@render jug(0,0,0)}
    <clipPath id="{id}-inside"><path d="M-37 -42 L27 -42 L21 31 Q5 37 -17 32 L-27 -31Z"/></clipPath>
    {#if jugLevel>0}
      {@const slope=-Math.tan(tip*Math.PI/180)}
      {@const h=Math.max(32-76*jugLevel,-43+38*slope)}
      <g clip-path="url(#{id}-inside)">
        <path d="M-42 {h-42*slope}L32 {h+32*slope}V100H-42Z" fill={blended} stroke="none"/>
        <path d="M-41 {h-41*slope}L32 {h+32*slope}" fill="none" stroke="#f69f78" stroke-width="2.3"/>
        {#if smooth<1}{#each jugPieces as s (s.i)}<g transform="translate({15*s.x+2*run*Math.sin(t*160+s.i)} {mix(h+3,31,(s.y+1)/2)}) rotate({s.angle+run*35}) scale({.69*(1-smooth)*ease(load,0,.25)})">{@render morsel(s.kind,s.i,1,1)}</g>{/each}{/if}
        {#if run>0}<path d="M-15 {h+3}q12 5 28 0m-20 5q7 3 12 0" fill="none" stroke="#efa077" opacity={run}/>{/if}
      </g>
    {/if}
    <path d="M-22 -15l3 30M16 -20h6m-6 10h5m-5 10h5" fill="none" stroke="#edf1da" stroke-width="1.4"/>
  </g>
  {@render stream(px,py,161,104+(32-76*jugLevel)*.82,'#c4472c',5.3,ease(f,.132,.169)-ease(f,.294,.322))}
  {@render stream(jx,jy,256,148+(1-amount)*10,blended,5.1,ease(f,.791,.818)-ease(f,.889,.916))}
  <g transform="translate({mix(112,163,cover)} {mix(166,68,cover)-27*Math.sin(Math.PI*cover)}) scale(.82)">
    <path d="M-33 -2Q-6 -10 39 -2L36 4Q3 -1 -31 4Z" fill="#556362" stroke="#3e5150"/>
    <ellipse cx="2" cy="-4" rx="8.5" ry="2.6" fill="#243b3c" stroke="#94a9a2" stroke-width="1.3"/>
    <g transform="translate(2 -7) scale(.36 .63)">{@render steam(t,run*.60)}</g>
  </g>
  <g transform="translate(83 171)"><ellipse rx="7.8" ry="2.8" fill="#77918f"/><path d="M-6.5 -.8v-5q6 -3 12.5 0v5q-5 3 -12.5 0Z" fill="#a5b9b1" stroke="#5d7674" stroke-width="1.2"/></g>
{/snippet}

<g transform="translate(160 105) scale({.49+.51*focus}) translate({-mix(325,160+330*across,focus)} -108)">
  {@render immersion(part(p,.045,.405))}
  <path d="M324 26v145" stroke="#ac9480" opacity=".55"/>
  <g transform="translate(330 0)">{@render countertop(part(p,.49,.925))}</g>
</g>
