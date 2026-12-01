<svelte:options namespace="svg" />
<script lang="ts">
  import Prep from './MatarPaneerPrep.svelte';
  import Fry from './MatarPaneerFry.svelte';
  import Sauce from './MatarPaneerSauce.svelte';
  import Serve from './MatarPaneerServe.svelte';
  import Ginger from './SamlarKariKhmerRedCurryPrep.svelte';
  import Tomatoes from './GigantesPlakiTomatoes.svelte';
  import Oil from './RiceWithMincedMeatAndBroccoli.svelte';
  let {step, progress}: {step:number; progress:number} = $props();
</script>

<g stroke="#41382d" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">
  {#if step===1 || step===3 || step===5}<Prep {step} {progress}/>
  {:else if step===2}<Ginger step={3} {progress}/>
  {:else if step===4}<Tomatoes step={8} {progress}/>
  {:else if step===6}<Oil step={7} {progress}/>
  {:else if step===7 || step===8}<Fry {step} {progress}/>
  {:else if step>=9 && step<=15}<Sauce {step} {progress}/>
  {:else if step>=16 && step<=18}<Serve {step} {progress}/>{/if}
</g>
