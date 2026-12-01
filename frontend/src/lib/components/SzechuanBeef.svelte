<svelte:options namespace="svg" />

<script lang="ts">
  import BeefPrep from './BeefStroganoffPrep.svelte';
  import Slurry from './PoultryHeartGoulash.svelte';
  import Prep from './SzechuanBeefPrep.svelte';
  import Wok from './SzechuanBeefWok.svelte';
  let {step,progress}:{step:number;progress:number}=$props();
</script>

<g stroke="#43392f" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round">
  {#if step===1}<g transform="translate(0 9)"><BeefPrep step={4} {progress}/></g>
  {:else if step>=2 && step<=4}<Prep {step} {progress}/>
  {:else if step===12}<Slurry step={12} {progress}/>
  {:else if (step>=5 && step<=11) || step===13}<Wok {step} {progress}/>{/if}
</g>
