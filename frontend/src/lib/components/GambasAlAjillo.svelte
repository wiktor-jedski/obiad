<svelte:options namespace="svg" />
<script lang="ts">
  import Prep from './GambasAlAjilloPrep.svelte';
  import Pot, { sliver, spoonful } from './GambasAlAjilloPot.svelte';
  import Slices from './GratinPitaSlices.svelte';
  import ChopParsley from './ShopskaSalad.svelte';
  import { whole } from './RatatouilleFood.svelte';
  import { board, ease, mix, part } from './ZucchiniKitchen.svelte';
  let {step,progress}:{step:number;progress:number}=$props();
  const id=$props.id();
  const bulbs=[[111,103],[230,102],[178,145]];
</script>

{#snippet clove()}
  <g transform="scale(1.76 .86) rotate(90) translate(0 6)">{@render whole('garlic')}</g>
{/snippet}
{#snippet slice(i:number)}
  <g transform="rotate({i%2?3:-3})">{@render sliver(0)}</g>
{/snippet}

<g transform={step===5?'translate(0 15)':undefined} stroke="#493c32" stroke-width="1.7" stroke-linejoin="round" stroke-linecap="round">
  {#if step>=1 && step<=3}<Prep {step} {progress}/>
  {:else if step===4}
    {@render board()}
    {#each bulbs as [x,y],i (x)}
      {@const run=part(progress,.02+.307*i,.319+.307*i)}
      <g transform="translate({x} {y}) scale(.94)">
        <Slices progress={run} whole={clove} section={slice} count={6} knife={progress>=.02+.307*i}/>
      </g>
    {/each}
  {:else if step===5}
    {@const scoop=ease(progress,.66,.85)}
    {@const x=mix(69,227,scoop)}
    {@const edge=x+11}
    {#if progress>=.64}
      {@render board()}
      <clipPath id="{id}-unscooped"><rect x={edge} y="90" width="180" height="65"/></clipPath>
    {/if}
    <g display={scoop===1?'none':undefined} clip-path={progress>=.64?`url(#${id}-unscooped)`:undefined}>
      <ChopParsley step={7} progress={part(progress,0,.64)}/>
    </g>
    {#if progress>=.64}
      {@const lift=ease(progress,.85,.98)}
      <g transform="translate({mix(x,151,lift)} {124-24*lift}) scale({.98+.26*lift})" opacity={ease(progress,.64,.68)}>
        {@render spoonful(part(edge,83,225))}
      </g>
    {/if}
  {:else if step>=6 && step<=9}<Pot {step} {progress}/>{/if}
</g>
