<svelte:options namespace="svg" />
<script lang="ts">
  import Prep from './TomYumSoupWithPrawnsPrep.svelte';
  import Prawns from './TomYumSoupWithPrawnsShellfish.svelte';
  import Hob from './TomYumSoupWithPrawnsHob.svelte';
  import Strain from './TomYumSoupWithPrawnsStrain.svelte';
  import Serve from './TomYumSoupWithPrawnsServe.svelte';
  let {step,progress}:{step:number;progress:number}=$props();
</script>
<g stroke="#423b31" stroke-width="1.85" stroke-linecap="round" stroke-linejoin="round">
  {#if step>=1 && step<=4}<Prep {step} {progress}/>
  {:else if step>=5 && step<=7}<Prawns {step} {progress}/>
  {:else if step>=11 && step<=13}<Strain {step} {progress}/>
  {:else if step===19}<Serve {progress}/>
  {:else if (step>=8 && step<=10) || (step>=14 && step<=18)}<Hob {step} {progress}/>{/if}
</g>
