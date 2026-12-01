<svelte:options namespace="svg" />
<script lang="ts">
  import KitchenOven from './KitchenOven.svelte';
  import Garlic from './GambasAlAjillo.svelte';
  import Squash from './SmokyLentilChiliWithSquashRoast.svelte';
  import Prep from './SmokyLentilChiliWithSquashPrep.svelte';
  import Wet from './SmokyLentilChiliWithSquashPulses.svelte';
  import Hob from './SmokyLentilChiliWithSquashHob.svelte';
  import Finish from './SmokyLentilChiliWithSquashFinish.svelte';
  import { ease } from './ZucchiniKitchen.svelte';
  let {step,progress}:{step:number;progress:number}=$props();
</script>

<g stroke="#493a2d" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">
  {#if step===1 || step===6 || step===7 || step===15 || step===18}<Wet {step} {progress}/>
  {:else if step===2}<KitchenOven heat={ease(progress,.04,.90)} setting="205°C / 400°F"/>
  {:else if step===3 || step===4 || step===5 || step===16}<Squash {step} {progress}/>
  {:else if step===8}<Prep {progress}/>
  {:else if step===9}<Garlic step={4} {progress}/>
  {:else if (step>=10 && step<=14) || step===17}<Hob {step} {progress}/>
  {:else if step>=19 && step<=21}<Finish {step} {progress}/>{/if}
</g>
