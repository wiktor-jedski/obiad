<svelte:options namespace="svg" />
<script lang="ts">
  import Beef from './BitterballenDutchMeatballsBeef.svelte';
  import ChopOnionParsley from './BelgianMeatballsInLiegeSyrupSauce.svelte';
  import MeltButter from './CannelloniWithPumpkinAndBechamelSauce.svelte';
  import Filling from './BitterballenDutchMeatballsFilling.svelte';
  import BeatEggs from './TonkatsuPork.svelte';
  import Shape from './BitterballenDutchMeatballsShape.svelte';
  import Fry from './BitterballenDutchMeatballsFry.svelte';
  let {step, progress}: {step:number; progress:number} = $props();
</script>

<g stroke="#493c33" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
  {#if step>=1 && step<=3}<Beef {step} {progress}/>
  {:else if step===4}<ChopOnionParsley step={1} {progress}/>
  {:else if step===5}<MeltButter step={13} {progress}/>
  {:else if step>=6 && step<=9}<Filling {step} {progress}/>
  {:else if step===11}<g transform="translate(0 26) scale(1 .79)"><BeatEggs step={4} {progress}/></g>
  {:else if step===10 || (step>=12 && step<=16)}<Shape {step} {progress}/>
  {:else if step>=17 && step<=19}<Fry {step} {progress}/>{/if}
</g>
