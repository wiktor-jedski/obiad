<svelte:options namespace="svg" />
<script lang="ts">
  import KitchenOven from './KitchenOven.svelte';
  import { ease } from './ZucchiniKitchen.svelte';
  import BeetPrep from './BeetrootLatkesPrep.svelte';
  import BeatEgg from './EggDropSoup.svelte';
  import MinceGarlic from './ChickenParmentierPrep.svelte';
  import GrateZest from './SalmonPrawnRisottoLemon.svelte';
  import Mix from './BeetrootLatkesMix.svelte';
  import HeatOil from './ZucchiniFrying.svelte';
  import Cook from './BeetrootLatkesCook.svelte';
  import HalveTomatoes from './ChickenLiverWithChickpeasPrep.svelte';
  import Sides from './BeetrootLatkesSides.svelte';
  let {step,progress}:{step:number;progress:number}=$props();
</script>

<g stroke="#493732" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round">
  {#if step===1}<KitchenOven heat={ease(progress,.04,.90)} setting="180°C" fanSetting="160°C"/>
  {:else if step>=2 && step<=4}<BeetPrep {step} {progress}/>
  {:else if step===5}<BeatEgg step={8} {progress}/>
  {:else if step===6}<MinceGarlic step={8} {progress}/>
  {:else if step===7}<GrateZest step={7} {progress}/>
  {:else if step===8}<Mix {progress}/>
  {:else if step===9}<HeatOil step={18} {progress}/>
  {:else if step>=10 && step<=13}<Cook {step} {progress}/>
  {:else if step===14}<BeetPrep {step} {progress}/>
  {:else if step===16}<HalveTomatoes step={6} {progress}/>
  {:else if step===15 || step===17 || step===18}<Sides {step} {progress}/>{/if}
</g>
