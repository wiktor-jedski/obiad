<svelte:options namespace="svg" />
<script lang="ts">
  import KitchenOven from './KitchenOven.svelte';
  import BeefPrep from './BeefStewPrep.svelte';
  import Prep from './BeefDumplingStewPrep.svelte';
  import Hob from './BeefDumplingStewHob.svelte';
  import Dough from './BeefDumplingStewDough.svelte';
  import Finish from './BeefDumplingStewFinish.svelte';
  import { ease } from './ZucchiniKitchen.svelte';
  let {step,progress}:{step:number;progress:number}=$props();
</script>

<g stroke="#493c32" stroke-width="1.85" stroke-linecap="round" stroke-linejoin="round">
  {#if step===1}<KitchenOven heat={ease(progress,.04,.89)} setting="180°C" fanSetting="160°C" />
  {:else if step>=2 && step<=6}<g transform={step===6?'translate(0 15)':undefined}><Prep {step} {progress}/></g>
  {:else if step===7}<BeefPrep step={2} {progress}/>
  {:else if step>=8 && step<=13}<g transform="translate(24 34) scale(.85)"><Hob {step} {progress}/></g>
  {:else if step>=15 && step<=17}<Dough {step} {progress}/>
  {:else if step===14 || (step>=18 && step<=22)}<Finish {step} {progress}/>{/if}
</g>
