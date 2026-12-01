<svelte:options namespace="svg" />
<script lang="ts">
  import Leftovers from './BreadOmeletteLeftovers.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { pot, lid, stream } from './OssobucoFood.svelte';
  import { beef, sizeOf } from './BeefMechadoFood.svelte';
  import { steam } from './PierogiFood.svelte';
  import { bowl, sieve, ease, part, mix } from './ZucchiniKitchen.svelte';
  import { beefPiece, broth, stock, plated, toppings, garnish } from './KenyanBeefCurryFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
</script>

{#snippet drain()}
  {@const move=ease(p,.08,.28)}
  {@const tilt=ease(p,.23,.44)-ease(p,.71,.85)}
  {@const empty=ease(p,.34,.72)}
  {@const gone=ease(p,.75,.93)}
  {@const uncover=ease(p,.02,.15)}
  {@const basketLift=ease(p,.81,.97)}
  {@const lipX=mix(133,176,move)-157*gone}
  {@const lipY=mix(110,64,move)-13*Math.sin(move*Math.PI)-42*gone}
  {@const basketY=111-27*basketLift}
  {@const angle=33*tilt*Math.PI/180}
  {@const flow=ease(p,.33,.41)-ease(p,.67,.75)}
  <g transform="translate(75 161) scale(.73) translate(-160 -177)">{@render burner(160,177,.32*(1-ease(p,.02,.08)))}</g>
  <g transform="translate(210 150) scale(.92 .86)">{@render bowl()}{@render stock(ease(p,.40,.77))}</g>
  {#if p>=.39 && p<.85}
    {@const drips=ease(p,.39,.45)-ease(p,.76,.85)}
    {#each [-9,1,10] as dx,i (dx)}
      {@const d=(p*12+i*.31)%1}
      <path d="M0 -3q-3 4 -.6 5q3 1 .6 -5Z" transform="translate({210+dx} {basketY+27+12*d*d})" stroke="none" fill={broth} opacity={drips*Math.sin(Math.PI*d)}/>
    {/each}
  {/if}
  <g transform="translate(210 {basketY}) scale(.78)">{@render sieve()}</g>
  {@render stream(lipX,lipY,208,basketY,broth,6.2,flow)}
  {#if gone<1}
    <g transform="translate({lipX} {lipY}) rotate({33*tilt}) scale(.58) translate(-261 -93)">
      {@render pot('#83715d')}
      {#if empty<1}<ellipse cx={160+91*empty} cy="93" rx={93*(1-empty)} ry={23*(1-empty)} fill={broth} stroke="none"/>{/if}
    </g>
  {/if}
  {#each beef as xy,i (xy)}
    {@const release=.41+.26*i/(beef.length-1)}
    {@const slide=ease(p,release-.14,release)}
    {@const fall=part(p,release,release+.115)}
    {@const x=.58*(xy[0]-261)*(1-slide)}
    {@const y=.58*(xy[1]-93)*(1-slide)}
    {@const targetX=210+(xy[0]-160)*.55}
    {@const targetY=basketY+(xy[1]-93)*.32-2}
    <g transform="translate({mix(lipX+x*Math.cos(angle)-y*Math.sin(angle),targetX,fall)} {mix(lipY+x*Math.sin(angle)+y*Math.cos(angle),targetY,fall*fall)}) rotate({(i%3-1)*8+33*tilt*(1-fall)+35*Math.sin(Math.PI*fall)}) scale({mix(.58,.68,fall)*sizeOf(i)})">{@render beefPiece(1,0,.58*(1-slide))}</g>
  {/each}
  {#if uncover<1}<g transform="translate({75-28*uncover} {110-105*uncover}) rotate({-14*uncover}) scale(.58)">{@render lid()}</g>{/if}
{/snippet}

{#snippet scatter()}
  {@const travel=ease(p,.19,.82)}
  {@const away=ease(p,.82,.99)}
  {@const tilt=ease(p,.07,.22)}
  {@const x=90+135*travel}
  {@const y=65-6*Math.sin(travel*Math.PI)}
  {@const angle=-51*tilt*Math.PI/180}
  <g transform="translate(160 123) scale(1.40 .98)">{@render bowl()}</g>
  <g transform="translate(160 119) scale(1.07 .91) translate(-160 -95)">{@render plated(false)}</g>
  <g transform="translate(155 100) scale(1.12 .89)">{@render steam(p,.45)}</g>
  {#if away<1}<g transform="translate({x+75*away} {y-62*away}) rotate({-51*tilt}) scale(.42) translate(71 0)">{@render bowl()}</g>{/if}
  {#each toppings as s (s.i)}
    {@const release=.21+.57*s.i/(toppings.length-1)}
    {@const slide=1-ease(p,release-.12,release)}
    {@const fall=part(p,release,release+.145)}
    {@const localX=(30+17*s.x)*slide}
    {@const localY=(-1+4*s.y)*slide}
    {@const atRelease=90+135*ease(release,.19,.82)}
    {@const launchY=65-6*Math.sin(Math.PI*ease(release,.19,.82))}
    {@const sx=(p<release?x:atRelease)+localX*Math.cos(angle)-localY*Math.sin(angle)}
    {@const sy=(p<release?y:launchY)+localX*Math.sin(angle)+localY*Math.cos(angle)}
    <g transform="translate({mix(sx,160+1.07*67*s.x,fall)} {mix(sy,119+.91*(-3+14*s.y),fall*fall)}) rotate({s.angle+40*Math.sin(Math.PI*fall)}) scale({mix(.57,1.08,fall)})">{@render garnish(s.i)}</g>
  {/each}
{/snippet}

{#if step===7}{@render drain()}
{:else if step===18}{@render scatter()}
{:else if step===19}
  <!-- Keep the shared lidding and refrigerator action without adding storage
       limits not given in this recipe. The tub is always below the cutout. -->
  <clipPath id="{id}-fridge"><path d="M0 104H145V0H320V200H0Z"/></clipPath>
  <g clip-path="url(#{id}-fridge)"><Leftovers step={6} progress={p}>
    {#snippet leftovers()}<g transform="scale(.52 .61) translate(-160 -95)">{@render plated(true)}</g>{/snippet}
  </Leftovers></g>
{/if}
