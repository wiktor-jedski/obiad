<svelte:options namespace="svg" />
<script lang="ts">
  import Roots from './FishStewWithRouillePrep.svelte';
  import OnionPrep from './OnionPrep.svelte';
  import Rings from './KoshariOnion.svelte';
  import Pumpkin from './ThaiPumpkinSoupPrep.svelte';
  import Eggs from './ChineseTomatoEggStirFryEggs.svelte';
  import { potato } from './PierogiFood.svelte';
  import { board, part } from './ZucchiniKitchen.svelte';
  import Pepper from './KaftejiPepper.svelte';
  import Fry from './KaftejiFry.svelte';
  import Finish from './KaftejiFinish.svelte';
  let {step,progress}:{step:number;progress:number}=$props();
  const bulbs=[[67,101],[151,99],[233,103],[95,148],[192,148]];
</script>

<g stroke="#493d30" stroke-width="1.85" stroke-linecap="round" stroke-linejoin="round">
  {#if step===1 || step===10}
    {@render board()}
    {#each bulbs as [x,y],i (x)}
      {@const t=part(progress*5-i)}
      {#if step===1 && t===0}<g transform="translate({x} {y}) scale(.83)">{@render potato(true)}</g>
      {:else if step===1}<g class="station" transform="translate({x} {y}) scale(.52) translate(-145 -120)"><Roots step={9} progress={t}/></g>
      {:else}<g class="station" class:idle={t===0 || t===1} transform="translate({x} {y-(i>2?9:0)}) rotate({i===2?45:0}) scale(.57) translate(-148 -115)"><OnionPrep action="peel" progress={t}/></g>{/if}
    {/each}
  {:else if step===2}<Roots step={10} {progress}/>
  {:else if step>=3 && step<=5 || step===12 || step===13 || step>=16 && step<=18}<Fry {step} {progress}/>
  {:else if step>=6 && step<=9 || step===14}<Pepper {step} {progress}/>
  {:else if step===11}<Rings step={14} {progress}/>
  {:else if step===15}<Pumpkin step={3} {progress}/>
  {:else if step===20}<Eggs step={3} {progress}/>
  {:else if step===19 || step>=21 && step<=25}<Finish {step} {progress}/>{/if}
</g>

<style>
  /* The five instances share one board. A waiting bulb has no knife above it. */
  .station :global(> path:nth-child(-n+3)), .station :global(> ellipse:nth-child(4)), .idle :global(> g:last-child) { display:none }
</style>
