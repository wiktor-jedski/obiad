<svelte:options namespace="svg" />
<script lang="ts">
  import Chopped from './CabbageSoupShchiPrep.svelte';
  import Carrots from './MoroccanCarrotSoupCarrots.svelte';
  import Potato from './PaprikaCreamPorkStewPrep.svelte';
  import Hob from './CreamyTomatoSoupHob.svelte';
  import Additions from './CreamyTomatoSoupAdditions.svelte';
  import Finish from './CreamyTomatoSoupFinish.svelte';
  import Blend from './CreamyTomatoSoupBlend.svelte';
  import { ease, mix, part } from './ZucchiniKitchen.svelte';
  let {step,progress}:{step:number;progress:number}=$props();
  const stations=[{y:0,a:.055,b:.30},{y:72,a:.345,b:.59},{y:140,a:.635,b:.92}];
</script>

<g stroke="#49392f" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">
  {#if step===1}
    {@const focus=ease(progress,0,.055)-ease(progress,.92,1)}
    {@const across=ease(progress,.30,.345)}
    {@const roots=ease(progress,.59,.635)}
    <g transform="translate(160 101) scale({.80+.20*focus}) translate(-160 {-mix(200,111+72*across+68*roots,focus)})">
      {#each stations as s,i (s)}
        {@const active=i===0?1-across:i===1?across-roots:roots}
        <g transform="translate(0 {s.y})" opacity={1-focus*(1-active)}>
          {#if i===2}<Carrots progress={part(progress,s.a,s.b)}/>{:else}<Chopped step={1} progress={part(progress,s.a,s.b)}/>{/if}
        </g>
      {/each}
    </g>
  {:else if step===2}<Potato step={16} progress={.5+.5*progress}/>
  {:else if step===3 || step===4 || step===7 || step===8 || step===9}<Hob {step} {progress}/>
  {:else if step===5 || step===6}<Additions {step} {progress}/>
  {:else if step===10}<Blend {progress}/>
  {:else if step>=11 && step<=14}<Finish {step} {progress}/>{/if}
</g>
