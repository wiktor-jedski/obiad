<svelte:options namespace="svg" />
<script lang="ts">
  import Prep from './KoshariPrep.svelte';
  import Grains from './KoshariGrains.svelte';
  import Pasta from './KoshariPasta.svelte';
  import Onion from './KoshariOnion.svelte';
  import Serving from './KoshariServing.svelte';
  let {step,progress}:{step:number;progress:number}=$props();
</script>

<g stroke="#493e33" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
  {#if step>=1 && step<=3 || step===6}<Prep {step} {progress}/>
  {:else if step===4 || step===5 || step>=7 && step<=10 || step===13}<Grains {step} {progress}/>
  {:else if step===11 || step===12}<Pasta {step} {progress}/>
  {:else if step>=14 && step<=18}<Onion {step} {progress}/>
  {:else if step>=19 && step<=22}<Serving {step} {progress}/>{/if}
</g>
