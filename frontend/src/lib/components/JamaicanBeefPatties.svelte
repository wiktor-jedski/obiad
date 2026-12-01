<svelte:options namespace="svg" />
<script lang="ts">
  import Dough from './JamaicanBeefPattiesDough.svelte';
  import Chill from './JamaicanBeefPattiesChill.svelte';
  import Filling from './JamaicanBeefPattiesFilling.svelte';
  import Shaping from './JamaicanBeefPattiesShaping.svelte';
  import Bake from './JamaicanBeefPattiesBake.svelte';
  import OnionPrep from './OnionPrep.svelte';
  import SpringOnions from './ChickenFriedRiceCuts.svelte';
  import GarlicPress from './PaprikaCreamPorkStewPrep.svelte';
  import { ease, mix, part } from './ZucchiniKitchen.svelte';
  let {step,progress}:{step:number;progress:number}=$props();
</script>

<g stroke="#493a30" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round">
  {#if step>=1 && step<=4}<Dough {step} {progress}/>
  {:else if step===5 || step===24}<Chill {step} {progress}/>
  {:else if step===6 || (step>=9 && step<=16)}<Filling {step} {progress}/>
  {:else if step===7}
    {@const pan=ease(progress,.39,.51)}
    {@const both=ease(progress,.90,.99)}
    {@const center=mix(mix(160,450,pan),305,both)}
    <g transform="translate(160 {mix(115,103,both)}) scale({1-.46*both}) translate({-center} -115)">
      <OnionPrep action="dice" progress={part(progress,.02,.395)}/>
      <g transform="translate(290 0)"><SpringOnions step={6} progress={part(progress,.50,.905)}/></g>
    </g>
  {:else if step===8}<GarlicPress step={8} {progress}/>
  {:else if step>=17 && step<=22}<Shaping {step} {progress}/>
  {:else if step===23 || (step>=25 && step<=27)}<Bake {step} {progress}/>{/if}
</g>
