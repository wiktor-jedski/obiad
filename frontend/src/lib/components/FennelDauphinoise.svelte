<svelte:options namespace="svg" />
<script lang="ts">
  import KitchenOven from './KitchenOven.svelte';
  import MinceGarlic from './ChickenParmentierPrep.svelte';
  import { ease } from './ZucchiniKitchen.svelte';
  import Prep from './FennelDauphinoisePrep.svelte';
  import Pan from './FennelDauphinoisePan.svelte';
  import Portions from './FennelDauphinoisePortions.svelte';
  let {step,progress}:{step:number;progress:number}=$props();
</script>

<g stroke="#493e33" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
  {#if step===1}<KitchenOven heat={ease(progress,.04,.90)} setting="180°C" fanSetting="160°C"/>
  {:else if step===2 || step===3}<Prep {step} {progress}/>
  {:else if step===4}<MinceGarlic step={8} {progress}/>
  {:else if step>=5 && step<=8}<Pan {step} {progress}/>
  {:else if step>=9 && step<=13}<Portions {step} {progress}/>{/if}
</g>
