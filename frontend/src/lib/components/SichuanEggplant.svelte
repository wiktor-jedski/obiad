<svelte:options namespace="svg" />
<script lang="ts">
  import EggplantCuts from './SichuanEggplantCuts.svelte';
  import Bowls from './SichuanEggplantBowls.svelte';
  import Pepper from './SichuanEggplantPepper.svelte';
  import Wok from './SichuanEggplantWok.svelte';
  import Garlic from './KatsuVegetables.svelte';
  import Ginger from './SamlarKariKhmerRedCurryPrep.svelte';
  import Scallions from './CabbageKimchiPrep.svelte';
  import HeatOil from './PattayaWok.svelte';
  import { ease } from './ZucchiniKitchen.svelte';
  let {step,progress}:{step:number;progress:number}=$props();
</script>

<g stroke="#42382e" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">
  {#if step===1}<EggplantCuts {progress}/>
  {:else if step===2||step===6||step===7||step===9}<Bowls {step} {progress}/>
  {:else if step===3}<Garlic step={3} {progress}/>
  {:else if step===4}<Ginger step={3} {progress}/>
  {:else if step===5}<Pepper {progress}/>
  {:else if step===8}<g transform="translate(0 16)"><Scallions step={11} {progress}/></g>
  {:else if step===10}
    <HeatOil step={6} {progress}/>
    <g fill="none" stroke="#f9dc89" stroke-width="1.3" opacity={.88*ease(progress,.6,.91)}>
      <path d="M{118+2*Math.sin(progress*23)} 120 q7 -2 14 -.6 m20 -4.6 q6 1 11 .2 m-18 10 q9 -2 15 -1"/>
    </g>
  {:else if step>=11 && step<=16}<Wok {step} {progress}/>{/if}
</g>
