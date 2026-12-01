<svelte:options namespace="svg" />
<script lang="ts">
  import Prep from './AyamPercikPrep.svelte';
  import Sauce from './AyamPercikSauce.svelte';
  import Marinade from './AyamPercikMarinade.svelte';
  import Roast from './AyamPercikRoast.svelte';
  import KitchenOven from './KitchenOven.svelte';
  import GreaseSheet from './CheeseBurekTray.svelte';
  import { ease } from './ZucchiniKitchen.svelte';
  let {step,progress}:{step:number;progress:number}=$props();
</script>

<g stroke="#483b30" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
  {#if step>=1&&step<=4}<Prep {step} {progress}/>
  {:else if step>=5&&step<=10}<Sauce {step} {progress}/>
  {:else if step===12}<KitchenOven heat={ease(progress,.04,.89)} setting="220°C / 425°F"/>
  {:else if step===13}<GreaseSheet step={15} {progress}/>
  {:else if step===11||(step>=14&&step<=17)}<Marinade {step} {progress}/>
  {:else if step>=18&&step<=21}<Roast {step} {progress}/>{/if}
</g>
