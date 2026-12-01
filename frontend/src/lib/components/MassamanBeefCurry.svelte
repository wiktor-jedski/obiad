<svelte:options namespace="svg" />
<script lang="ts">
  import KitchenOven from './KitchenOven.svelte';
  import PotatoChunks from './BengaliChickenCurryWithPotatoesPrep.svelte';
  import BeefStrips from './BeefStroganoffPrep.svelte';
  import Prep from './MassamanBeefCurryPrep.svelte';
  import Hob from './MassamanBeefCurryHob.svelte';
  import Finish from './MassamanBeefCurryFinish.svelte';
  import { ease, mix } from './ZucchiniKitchen.svelte';
  let {step,progress}:{step:number;progress:number}=$props();
</script>

<g stroke="#49392f" stroke-width="1.85" stroke-linecap="round" stroke-linejoin="round">
  {#if step===1}
    <KitchenOven setting="200°C" fanSetting="180°C" heat={ease(progress,.04,.94)}/>
  {:else if step===4}
    {@const dial=ease(progress,.12,.76)}
    <KitchenOven setting={`${200-5*Math.round(4*dial)}°C`} fanSetting={`${180-5*Math.round(4*dial)}°C`} heat={mix(1,.70,dial)}/>
  {:else if step===2 || step===3 || step===6 || step===16}<Prep {step} {progress}/>
  {:else if step===5}<PotatoChunks step={2} {progress}/>
  {:else if step===7}<g transform="translate(0 8)"><BeefStrips step={4} {progress}/></g>
  {:else if step>=8 && step<=13}<Hob {step} {progress}/>
  {:else if step===14 || step===15 || step===17 || step===18}<Finish {step} {progress}/>{/if}
</g>
