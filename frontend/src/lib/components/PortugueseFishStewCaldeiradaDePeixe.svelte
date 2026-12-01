<svelte:options namespace="svg" />
<script lang="ts">
  import OnionPrep from './OnionPrep.svelte';
  import PepperDice from './ChiliConCarnePepper.svelte';
  import CodCut from './FishInGreekStyleFish.svelte';
  import Bruschetta from './MozzarellaBruschetta.svelte';
  import Leaves from './ChickenCouscousPrep.svelte';
  import Prep from './PortugueseFishStewCaldeiradaDePeixePrep.svelte';
  import Seafood from './PortugueseFishStewCaldeiradaDePeixeSeafood.svelte';
  import Hob from './PortugueseFishStewCaldeiradaDePeixeHob.svelte';
  import Toast from './PortugueseFishStewCaldeiradaDePeixeToast.svelte';
  let {step, progress}: {step:number; progress:number} = $props();
</script>

<g stroke="#493f34" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">
  {#if step===1}<OnionPrep action="dice" {progress}/>
  {:else if step===3}<PepperDice progress={.34+.66*progress}/>
  {:else if step===2 || step===5 || step===6 || step===9}<Prep {step} {progress}/>
  {:else if step===13}<CodCut step={15} {progress}/>
  {:else if step===14 || step===15}<Seafood {step} {progress}/>
  {:else if step===21 || step===22}<Bruschetta step={step-20} {progress}/>
  {:else if step===23 || step===24}<Toast {step} {progress}/>
  {:else if step===25}<Leaves step={2} {progress}/>
  {:else if step===4 || step===7 || step===8 || (step>=10 && step<=12) || (step>=16 && step<=20) || step===26}<Hob {step} {progress}/>{/if}
</g>
