<svelte:options namespace="svg" />
<script lang="ts">
  import Starter from './TurkishLahmacunStarter.svelte';
  import Tomatoes from './TurkishLahmacunTomatoes.svelte';
  import Chillies from './TurkishLahmacunChillies.svelte';
  import Herbs from './TurkishLahmacunHerbs.svelte';
  import Filling from './TurkishLahmacunFilling.svelte';
  import Bread from './TurkishLahmacunBread.svelte';
  import KitchenOven from './KitchenOven.svelte';
  import { ease } from './ZucchiniKitchen.svelte';
  let { step, progress }: { step:number; progress:number } = $props();
</script>

<g stroke="#493a2e" stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round">
  {#if step >= 1 && step <= 6}<Starter {step} {progress}/>
  {:else if step === 7}<KitchenOven heat={ease(progress,.04,.90)} setting="240°C" fanSetting="220°C"/>
  {:else if step >= 9 && step <= 11}<Tomatoes {step} {progress}/>
  {:else if step === 12 || step === 13}<Chillies {step} {progress}/>
  {:else if step >= 14 && step <= 16}<Herbs {step} {progress}/>
  {:else if step === 17 || step === 18}<Filling {step} {progress}/>
  {:else if step === 8 || (step >= 19 && step <= 24)}<Bread {step} {progress}/>{/if}
</g>
