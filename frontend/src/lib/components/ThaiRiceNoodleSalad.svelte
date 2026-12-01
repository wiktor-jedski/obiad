<svelte:options namespace="svg" />
<script lang="ts">
  import Noodles from './ThaiRiceNoodleSaladNoodles.svelte';
  import Limes from './ChilliPrawnLinguineDressing.svelte';
  import Prep from './ThaiRiceNoodleSaladPrep.svelte';
  import Salad from './ThaiRiceNoodleSaladServing.svelte';
  import Ginger from './SamlarKariKhmerRedCurryPrep.svelte';
  import Oil from './RiceWithMincedMeatAndBroccoli.svelte';
  import Pork from './ThaiRiceNoodleSaladPork.svelte';
  import Steak from './ThaiRiceNoodleSaladSteak.svelte';
  let {step,progress}:{step:number;progress:number}=$props();
</script>

<g stroke="#41382d" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">
  {#if step>=1 && step<=3}<Noodles {step} {progress}/>
  {:else if step===4 || step===5}<Limes step={step-3} {progress}/>
  {:else if step===6 || step===7 || step===8 || step===22}<Prep {step} {progress}/>
  {:else if step===9 || step===13 || step===14 || step===23 || step===24}<Salad {step} {progress}/>
  {:else if step===10}<Ginger step={3} {progress}/>
  {:else if step===11 || step===15}<Oil step={7} {progress}/>
  {:else if step===12}<Pork {progress}/>
  {:else if step>=16 && step<=21}<Steak {step} {progress}/>{/if}
</g>
