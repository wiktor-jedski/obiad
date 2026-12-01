<svelte:options namespace="svg" />
<script lang="ts">
  import Beans from './GigantesPlakiBeans.svelte';
  import CrushGarlic from './BlackBeansHotpotPrep.svelte';
  import ChopParsley from './ShopskaSalad.svelte';
  import KitchenOven from './KitchenOven.svelte';
  import { ease, part } from './ZucchiniKitchen.svelte';
  import Rub from './SpanishStyleSlowCookedLambShoulderBeansRub.svelte';
  import Prep from './SpanishStyleSlowCookedLambShoulderBeansPrep.svelte';
  import Braise from './SpanishStyleSlowCookedLambShoulderBeansBraise.svelte';
  import Finish from './SpanishStyleSlowCookedLambShoulderBeansFinish.svelte';
  let {step,progress}:{step:number;progress:number}=$props();
</script>

<g stroke="#513e32" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
  {#if step===1}<Beans {step} {progress}/>
  {:else if step===2}
    {@const first=1-ease(progress,.25,.30)}
    {@const last=ease(progress,.70,.75)}
    {#if first>0}<g opacity={first}><Beans step={5} progress={part(progress,0,.255)}/></g>{/if}
    {#if first<1 && last<1}<g opacity={(1-first)*(1-last)}><Beans step={3} progress={part(progress,.275,.675)}/></g>{/if}
    {#if last>0}<g opacity={last}><Beans step={5} progress={part(progress,.725,.985)}/></g>{/if}
  {:else if step===3}<CrushGarlic step={2} {progress}/>
  {:else if step>=4 && step<=7}<Rub {step} {progress}/>
  {:else if step===8}<KitchenOven heat={ease(progress,.04,.89)} setting="150°C" fanSetting="130°C"/>
  {:else if step===9 || step===10 || step===15 || step===16}<Prep {step} {progress}/>
  {:else if (step>=11 && step<=14) || (step>=17 && step<=19)}<Braise {step} {progress}/>
  {:else if step===20}<ChopParsley step={7} {progress}/>
  {:else if step===21 || step===22}<Finish {step} {progress}/>{/if}
</g>
