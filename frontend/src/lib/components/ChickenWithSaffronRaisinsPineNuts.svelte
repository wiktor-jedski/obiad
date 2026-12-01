<svelte:options namespace="svg" />
<script lang="ts">
  import Slices from './GratinPitaSlices.svelte';
  import ChefKnife from './ChefKnife.svelte';
  import KitchenOven from './KitchenOven.svelte';
  import Hob from './ChickenWithSaffronRaisinsPineNutsHob.svelte';
  import Finish from './ChickenWithSaffronRaisinsPineNutsFinish.svelte';
  import { board, onionDie, part, ease } from './ZucchiniKitchen.svelte';
  import { peeledOnion } from './OnionPrep.svelte';
  import { whole } from './RatatouilleFood.svelte';
  import { sprig, chopped } from './ChickenCouscousFood.svelte';
  import { garlic } from './CoqAuVinFood.svelte';
  import { defs } from './BakedChickenDrumsticksWithPotatoesFood.svelte';
  import { crystals, mill } from './IrishStewFood.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { cover, steam } from './ChickenCouscousTools.svelte';
  import { cuts, joint, legPan } from './ChickenWithSaffronRaisinsPineNutsFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const rawPlate=cuts.map(([x,y,a])=>[156+(x-146)*1.32,120+(y-120)*1.51,a]);
</script>

{#snippet onion()}<g transform="translate(-148 -115)">{@render peeledOnion()}</g>{/snippet}
{#snippet cloves()}{#each [-26,0,26] as x (x)}<g transform="translate({x} {x===0?-5:4}) rotate({x*.3}) scale(.59)">{@render whole('garlic')}</g>{/each}{/snippet}
{#snippet bunch()}{#each [-1,0,1] as i (i)}<g transform="translate({5*i} {4*i}) rotate({i*21}) scale(1.14)">{@render sprig()}</g>{/each}{/snippet}
{#snippet dices(i:number)}
  {#each [-1,0,1] as row (row)}{#each [-1,1] as col (col)}
    <g transform="translate({5*col+2*Math.sin(i+row)} {10*row+2*Math.cos(i+col)}) rotate({(i+row)*19+col*13}) scale(1.47)">{@render onionDie()}</g>
  {/each}{/each}
{/snippet}
{#snippet mince(i:number)}
  {#each [-1,0,1] as row (row)}{#each [-1,1] as col (col)}
    <g transform="translate({3.7*col+2*Math.sin(i+row)} {6.2*row+1.6*col}) scale(1.72)">{@render garlic(i+row+col)}</g>
  {/each}{/each}
{/snippet}
{#snippet leaves(i:number)}
  {#each [-1,0,1] as row (row)}{#each [-1,1] as col (col)}
    <g transform="translate({4*col+2*Math.cos(i+row)} {6.6*row+1.4*col}) rotate({i*11+row*23+col*17}) scale(1.25)">{@render chopped()}</g>
  {/each}{/each}
{/snippet}

{@render defs(id)}
<g stroke="#493b30" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round">
  {#if step===1}
    {@const gather=ease(p,.465,.52)}
    {@const scrape=ease(p,.443,.465)-ease(p,.52,.545)}
    {@render board()}
    {#each [0,1] as i (i)}
      {#snippet onionCut(n:number)}<g transform="translate(0 {i?-10:14})">{@render dices(n)}</g>{/snippet}
      <g transform="translate({83+5*i} {102+38*i-17*i*gather}) scale(.59)"><Slices progress={part(p,.01+i*.22,.23+i*.22)} count={4} whole={onion} section={onionCut} knife={p>=i*.22 && p<.23+i*.22}/></g>
    {/each}
    <g transform="translate(161 128) scale(.71)"><Slices progress={part(p,.545,.755)} count={5} whole={cloves} section={mince} knife={p>=.545 && p<.755}/></g>
    <g transform="translate(245 127) scale(.79)"><Slices progress={part(p,.755,.98)} count={6} whole={bunch} section={leaves} knife={p>=.755}/></g>
    {#if scrape>0}<g opacity={scrape}><ChefKnife transform={`translate(90 ${163-17*gather+10*(1-scrape)}) rotate(6) scale(.76)`}/></g>{/if}
  {:else if step===2}
    <g transform="translate(156 123) scale(1.48 1.94)">{@render plate()}</g>
    {#each rawPlate as c,i (c)}<g transform="translate({c[0]} {c[1]}) rotate({c[2]}) scale(1.08)">{@render joint(id,i,0,0,0,false)}</g>{/each}
    {@render crystals(part(p,.01,.46),100,59,120,54,false,rawPlate)}
    {@render mill(part(p,.46,.96),209,67,120,55,rawPlate)}
  {:else if step===10}
    <g transform="translate(-10 52) scale(.43)">{@render legPan(id,.25,.13,.64)}{@render cover(0,.84)}{@render steam(200,88,p)}</g>
    <g transform="translate(83 31) scale(.85)"><KitchenOven setting="200°C" fanSetting="180°C" heat={ease(p,.04,.94)}/></g>
  {:else if step===11 || step===15}<Finish {id} {step} progress={p}/>
  {:else if (step>=3 && step<=9)||(step>=12 && step<=14)}<Hob {id} {step} progress={p}/>{/if}
</g>
