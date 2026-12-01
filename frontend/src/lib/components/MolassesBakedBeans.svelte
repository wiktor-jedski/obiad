<svelte:options namespace="svg" />
<script lang="ts">
  import Beans from './MolassesBakedBeansBeans.svelte';
  import Onion from './MolassesBakedBeansOnion.svelte';
  import Hob from './MolassesBakedBeansHob.svelte';
  import Bake from './MolassesBakedBeansBake.svelte';
  import Bacon from './MolassesBakedBeansBacon.svelte';
  import KitchenOven from './KitchenOven.svelte';
  import { ease } from './ZucchiniKitchen.svelte';
  let {step,progress}:{step:number;progress:number}=$props();
</script>

<g stroke="#49392f" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
  {#if step>=1 && step<=4}<Beans {step} {progress} />
  {:else if step===5}<KitchenOven heat={ease(progress,.04,.90)} setting="160°C" />
  {:else if step===6}<Onion {progress} />
  {:else if step===7}<Bacon {progress} />
  {:else if step>=8 && step<=11}<Hob {step} {progress} />
  {:else if step===12 || step===13}<Bake {step} {progress} />{/if}
</g>
