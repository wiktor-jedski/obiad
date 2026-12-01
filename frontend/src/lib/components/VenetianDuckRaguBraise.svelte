<svelte:options namespace="svg" />
<script lang="ts">
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { leg, pan, platter, browningPlate, legs, solids, aromatics, sauce, herbs, tomato } from './VenetianDuckRaguFood.svelte';
  import Transfer from './VenetianDuckRaguTransfer.svelte';
  import { lid, bay, bubbles, stream, cupPour } from './OssobucoFood.svelte';
  import { steam, thermometer } from './ChickenCouscousTools.svelte';
  import { openedCan } from './ChiliConCarneFood.svelte';
  import { seasoning } from './SeswaaFood.svelte';
  import { powderSpoon } from './FlamicheFood.svelte';
  import { timer } from './PadThai.svelte';
  import { ease, part, mix } from './ZucchiniKitchen.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const baySites=[[-14,9,-22],[34,-8,24]];
</script>

{#snippet cookingLegs(tender:number, movement=0)}
  {#each legs as l,i (l)}<g transform="translate({l[0]+movement*Math.sin(i+1)} {l[1]+movement*.23*Math.cos(i)}) rotate({l[2]+movement*.7}) scale(.87 .713)">{@render leg(1,tender,1)}</g>{/each}
{/snippet}
{#snippet brothEdges(amount:number)}
  <path d="M77 106q10 3 22 2l-5 2q-10 .7 -17 -4m44 11q12 2 19 -1l-2 2q-9 4 -17 -1m63 -1q12 0 25 -4q-3 4 -14 5Z" fill="#ab573b" stroke="none" opacity={amount}/>
{/snippet}
{#if step===10}
  {@const widen=ease(p,.34,.45)}
  {@const cx=mix(105,160,widen)}
  {@const cy=mix(117,101,widen)}
  {@const size=mix(.73,1,widen)}
  {@const px=mix(240,405,widen)}
  {@const wine=part(p,.425,.615)}
  {@const tomatoes=part(p,.615,.814)}
  {@const stock=part(p,.814,.995)}
  {@const red=ease(tomatoes,.25,.83)}
  {@const level=.55*ease(wine,.25,.80)+.32*red+.13*ease(stock,.23,.80)}
  <g transform="translate({cx} {cy}) scale({size})">{@render pan(.50,.80,1)}{@render aromatics()}{@render sauce(level,red)}</g>
  {#if widen<1}<g transform="translate({px} 133) scale(.71)">{@render browningPlate()}</g>{/if}
  <Transfer progress={part(p,.013,.35)} fromPan={false} {cx} {cy} {size} {px} py={133} plateSize={.71}/>
  {@render brothEdges(level)}
  {#if wine>0 && wine<1}<g opacity={ease(wine,0,.08)-ease(wine,.89,1)}>{@render cupPour(wine,147,50,154,100,'#863d50',1,.84)}</g>{/if}
  {#if tomatoes>0 && tomatoes<1}
    {@const tip=ease(tomatoes,.06,.24)-ease(tomatoes,.83,.98)}
    <g opacity={ease(tomatoes,0,.07)-ease(tomatoes,.90,1)}>
      {@render stream(162,51,156,101,'#bb5135',6,ease(tomatoes,.21,.32)-ease(tomatoes,.75,.86))}
      <g transform="translate(162 51) rotate({121*tip}) scale(.85) translate(-19 0)">{@render openedCan('tomato',1-red)}</g>
      {#each solids.slice(0,12) as s (s.i)}
        {@const drop=part(tomatoes,.19+s.i*.039,.36+s.i*.039)}
        {#if drop>0 && drop<1}<g transform="translate({mix(162,156+22*s.x,drop)} {mix(51,101+s.y*8,drop*drop)}) rotate({25+drop*s.angle}) scale(.85)">{@render tomato(s.i)}</g>{/if}
      {/each}
    </g>
  {/if}
  {#if stock>0 && stock<1}<g opacity={ease(stock,0,.08)-ease(stock,.90,1)}>{@render cupPour(stock,184,48,184,102,'#cfac62',1,.84)}</g>{/if}
{:else if step===11}
  {@const scatter=part(p,.02,.28)}
  {@const leaves=part(p,.26,.48)}
  {@const sugar=part(p,.48,.64)}
  {@const simmer=ease(p,.76,.98)}
  <g transform="translate(160 101)">{@render pan(.50-.18*simmer)}{@render sauce(1)}{@render cookingLegs(0)}</g>
  {@render brothEdges(1)}
  {#if scatter<1}<g transform="translate({133-34*ease(scatter,.73,1)} {53-18*ease(scatter,.73,1)}) rotate({20*ease(scatter,.04,.30)})" opacity={1-ease(scatter,.78,1)}>{@render platter(.59,.51)}</g>{/if}
  {#each solids as s (s.i)}
    {@const go=ease(scatter,.09+s.i*.013,.34+s.i*.014)}
    <path d="m-2.2 .9 4 -1.7" stroke={s.i%3?'#667d4b':'#839153'} stroke-width="1.7" transform="translate({mix(133+24*s.x,160+86*s.x,go)} {mix(52+6*s.y+5*s.x*ease(scatter,.04,.30),101+17*s.y,go*go)}) rotate({s.angle*2})"/>
  {/each}
  {#if leaves>0}
    {#each baySites as site,i (site)}
      {@const fall=ease(leaves,.10+.29*i,.57+.30*i)}
      <g transform="translate({mix(173+11*i,160+site[0],fall)} {mix(48-4*i,101+site[1],fall*fall)}) rotate({site[2]+(1-fall)*32}) scale(.72)" opacity={ease(leaves,0,.1)}>{@render bay()}</g>
    {/each}
  {/if}
  {#if sugar>0 && sugar<1}{@render powderSpoon(sugar,154,102,'#fffae5')}{/if}
  <g transform="translate(0 8)">{@render seasoning(part(p,.635,.744),false,140)}{@render seasoning(part(p,.744,.85),true,181)}</g>
  {@render bubbles(p,160,103,84,17,simmer*.69)}<g opacity={simmer}>{@render steam(217,85,p)}</g>
{:else if step===12}
  {@const cook=ease(p,.17,.80)}
  {@const lift=1-ease(p,.02,.16)+ease(p,.33,.41)-ease(p,.55,.63)+ease(p,.74,.83)}
  {@const stir=part(p,.39,.56)}
  {@const a=stir*2*Math.PI}
  <g transform="translate(160 101)">{@render pan(.32-.14*ease(p,0,.18))}{@render sauce(1-.04*cook)}{@render cookingLegs(cook,3*Math.sin(a))}{@render herbs(1)}</g>
  {@render brothEdges(1)}{@render bubbles(p,160,103,83,17,.47)}
  {#if stir>0 && stir<1}<g opacity={ease(stir,0,.16)-ease(stir,.85,1)}><WoodenSpoon x={160+48*Math.sin(a)} y={102+8*Math.cos(a)-29*(1-ease(stir,0,.17))} angle={23-16*Math.sin(a)}/></g>{/if}
  <g opacity={.45+.50*lift}>{@render steam(213,82,p)}</g>
  {#if lift<1}<g transform="translate({160-68*lift} {103-87*lift}) rotate({-24*lift}) scale(1 1.1)" opacity={1-ease(lift,.75,1)}>{@render lid()}</g>{/if}
  <g transform="translate(0 0) scale(.85)">{@render timer('2 h',cook)}</g>
  <!-- Insert the probe into the meaty end, not the protruding bone. -->
  <g transform="translate(25 -27)">{@render thermometer(.68+.32*part(p,.82,.98),'74°C')}</g>
{:else if step===13}
  {@const move=ease(p,0,.20)}
  {@const cx=mix(160,105,move)}
  {@const cy=mix(101,117,move)}
  {@const size=mix(1,.73,move)}
  {@const px=mix(405,240,move)}
  <g transform="translate({cx} {cy}) scale({size})">{@render pan(.18)}{@render sauce(.96)}{@render herbs(1)}{@render bubbles(p,0,0,82,17,.34)}</g>
  <g transform="translate({px} 133) scale(.71)">{@render platter(1.58,1.87)}</g>
  <Transfer progress={part(p,.20,.99)} fromPan={true} {cx} {cy} {size} {px} py={133} plateSize={.71} braise={1}/>
{/if}
