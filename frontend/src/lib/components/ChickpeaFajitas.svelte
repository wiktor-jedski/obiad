<svelte:options namespace="svg" />
<script lang="ts">
  import KitchenOven from './KitchenOven.svelte';
  import Drain from './CurryWithZucchiniChickpeasAndMushroomsPrep.svelte';
  import Onion from './RibollitaPrep.svelte';
  import Garnish from './GrilledCornWithGarlicMayoGratedCheesePrep.svelte';
  import Lime from './SamlarKariKhmerRedCurryPrep.svelte';
  import Griddle from './CurryKebabs.svelte';
  import Roast from './ChickpeaFajitasRoast.svelte';
  import Tomatoes from './ChickpeaFajitasTomatoes.svelte';
  import Bowls from './ChickpeaFajitasBowls.svelte';
  import Table from './ChickpeaFajitasTable.svelte';
  import { ease } from './ZucchiniKitchen.svelte';
  let {step,progress}:{step:number;progress:number}=$props();
</script>

<g stroke="#493c31" stroke-width="1.85" stroke-linecap="round" stroke-linejoin="round">
  {#if step===1}<KitchenOven setting="200°C" fanSetting="180°C" heat={ease(progress,.04,.94)}/>
  {:else if step===3}<Drain step={3} {progress}/>
  {:else if step===2 || (step>=4 && step<=6)}<Roast {step} {progress}/>
  {:else if step===7}<Tomatoes {progress}/>
  {:else if step===8}<Onion step={11} {progress}/>
  {:else if step>=9 && step<=13}<Bowls {step} {progress}/>
  {:else if step===14}<Lime step={5} {progress}/>
  {:else if step===15}<Garnish step={5} {progress}/>
  {:else if step===16}<Griddle step={5} {progress}/>
  {:else if step>=17 && step<=19}<Table {step} {progress}/>{/if}
</g>
