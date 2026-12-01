<svelte:options namespace="svg" />
<script lang="ts">
  import OnionPrep from './OnionPrep.svelte';
  import GridDice from './ZucchiniLecsoGridDice.svelte';
  import { board, onionDie, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { onionColumns, onionEndX, onionEndY, kinds, produceX } from './PolloEnSalsaFood.svelte';
  let {progress:p}:{progress:number}=$props();
  const aside=$derived(ease(p,.88,.99));
  const spread=$derived(ease(p,.29,.34));
  const beats=[.34,.61,.88];
</script>

<g transform="translate({31*aside} {-21*aside}) translate(160 118) scale({1-.16*aside}) translate(-160 -118)">
  {@render board()}
  {#each kinds as kind,n (kind)}
    <g class:tomato={kind==='tomato'} transform="translate({produceX[n]} 121) scale(.77)">
      <GridDice {kind} progress={part(p,beats[n],beats[n+1])} knife={p>=beats[n] && p<beats[n+1]}/>
    </g>
  {/each}
  <g transform="translate(85 120) scale(.76) translate(-148 -115)">
    <g class="station" display={p<.29?undefined:'none'}><OnionPrep action="dice" progress={part(p,0,.29)}/></g>
    {#if p>=.29}
      {#each onionColumns as x,c (x)}
        {#each [0,1,2,3,4,5] as b (b)}
          <g transform="translate({mix(x-15+3*(b%2),onionEndX(c,b),spread)} {mix(123+Math.floor(b/2)*8+(b%2?7:-2),onionEndY(b),spread)}) rotate({(b%2?21:-14)*(1-spread)}) scale({1-.19*spread})">{@render onionDie()}</g>
        {/each}
      {/each}
    {/if}
  </g>
</g>

<style>
  /* Keep the shared knife and onion on the one board holding all three ingredients. */
  .station > :global(path), .station > :global(ellipse) { display:none; }
  /* Colour the rendered SVG instances, not just the peeled tomato in their definition. */
  .tomato :global(use) { filter: saturate(2.4) hue-rotate(-14deg) brightness(.8); }
</style>
