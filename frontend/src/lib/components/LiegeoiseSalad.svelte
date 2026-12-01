<svelte:options namespace="svg" />

<script lang="ts">
  import Prep from './LiegeoiseSaladPrep.svelte';
  import Pots from './LiegeoiseSaladPots.svelte';
  import Serve from './LiegeoiseSaladServe.svelte';
  import OnionPrep from './OnionPrep.svelte';
  import ShopskaSalad from './ShopskaSalad.svelte';
  import Skillet from './Skillet.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { board, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  import { counterBase, panToCounter, fat } from './CarbonaraFood.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { strip } from './LiegeoiseSaladFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const pork=sites(16).sort((a,b)=>a.y-b.y);
</script>

<g stroke="#42382e" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
  {#if step===1 || step===2 || step===6 || step===7 || step===10 || step===17 || step===18}
    <Prep {step} progress={p}/>
  {:else if step===3 || step===4 || step===5 || step===8 || step===9}
    <Pots {step} progress={p}/>
  {:else if step===11 || step===12}
    {@const frying=step===11}
    {@const move=frying?0:ease(p,.08,.56)}
    {@const stir=frying?part(p,.40,.87):1}
    {@const r=stir*Math.PI*2}
    {@const heat=frying?ease(p,.12,.43)*.64:.64*(1-ease(p,.31,.60))}
    {@const glisten=frying?ease(p,.31,.87):1}
    {@const cook=frying?ease(p,.34,.92):1}
    {@const steamAmount=frying?ease(p,.33,.74):1-ease(p,.32,.94)}
    {@const tilt=frying?ease(p,.025,.165):1}
    {@const boardOut=frying?ease(p,.37,.48):1}
    {@const ax=133-183*boardOut}
    {@const ay=65-28*boardOut}
    {@const rad=23*tilt*Math.PI/180}
    {@render counterBase(move,heat)}
    {#if frying && boardOut<1}<g transform="translate({ax} {ay}) rotate({23*tilt}) scale(.50 .47) translate(-282 -121)">{@render board()}</g>{/if}
    <g transform={panToCounter(move)}><g transform="translate({146*move} {-11*Math.sin(Math.PI*move)})">
      <Skillet/>{@render fat(.67*glisten,1)}
      {#each pork as s (s.i)}
        {@const at=.148+.0095*s.i}
        {@const drop=frying?part(p,at,at+.115):1}
        {@const slide=1-ease(p,at-.11,at)}
        {@const dx=(-58+s.x*42)*slide}
        {@const dy=s.y*10*slide}
        {@const x=146+72*(s.x*Math.cos(r)-s.y*Math.sin(r))}
        {@const y=120+19*(s.y*Math.cos(r)+s.x*Math.sin(r))}
        <g transform="translate({mix(ax+dx*Math.cos(rad)-dy*Math.sin(rad),x,drop)} {mix(ay+dx*Math.sin(rad)+dy*Math.cos(rad),y,drop*drop)}) rotate({mix(75+s.angle*.20+tilt*23,s.angle+.25*s.angle*Math.sin(r),drop)}) scale({mix(.62,1.10,drop)})">{@render strip(cook)}</g>
      {/each}
      {#if steamAmount>0}<g opacity={steamAmount*.76}>{@render steam(141,96,p)}</g>{/if}
      {#if frying && stir>0 && stir<1}
        {@const reach=ease(stir,0,.14)-ease(stir,.85,1)}
        <g opacity={reach}><WoodenSpoon x={146+53*Math.cos(r)} y={119+11*Math.sin(r)-32*(1-reach)} angle={18+21*Math.sin(r)}/></g>
      {/if}
    </g></g>
  {:else if step===13}
    {@const across=ease(p,.425,.535)}
    {@const both=ease(p,.903,.99)}
    {@const scale=mix(1,.53,both)}
    <g transform="translate({mix(160-323*across,80,both)} {mix(121,117,both)}) scale({scale}) translate(-160 -121)"><OnionPrep action="dice" progress={part(p,.012,.421)}/></g>
    <g transform="translate({mix(483-323*across,238,both)} {mix(121,125,both)}) scale({scale}) translate(-160 -121)"><ShopskaSalad step={7} progress={part(p,.535,.903)}/></g>
  {:else if step===14 || step===15 || step===16 || step===19 || step===20}
    <Serve {step} progress={p}/>
  {/if}
</g>
