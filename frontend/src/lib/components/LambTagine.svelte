<svelte:options namespace="svg" />
<script lang="ts">
  import Garlic from './FalafelPitaPrep.svelte';
  import Squash from './PorotosGranadosChileanBeanStewPrep.svelte';
  import DiceSquash from './LambTagineSquash.svelte';
  import DiceLamb from './IrishStewLamb.svelte';
  import Prep from './LambTaginePrep.svelte';
  import Hob from './LambTagineHob.svelte';
  import Serving from './LambTagineServing.svelte';
  import { ease } from './ZucchiniKitchen.svelte';
  let {step, progress}: {step:number; progress:number} = $props();
  const panFrame=$derived(step===20?1-ease(progress,.85,.98):1);
</script>

<g stroke="#513c2f" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
  {#if step===1 || step===2 || step===4}<Prep {step} {progress}/>
  {:else if step===3}<Garlic step={4} {progress}/>
  {:else if step===5 || step===6}<Squash step={step-3} {progress}/>
  {:else if step===7}<DiceSquash {progress}/>
  {:else if step===8}
    <!-- A red non-slip surround identifies the separate raw-meat board. -->
    <path d="M47 70h220q6 0 8 7l27 82q5 21-14 23H32q-18 0-13-20l23-84q1-8 5-8Z" fill="#ae675c" stroke="#804f47"/>
    <DiceLamb step={12} {progress}/>
  {:else if step>=9 && step<=20}
    <g transform="translate(160 196) scale({1-.10*panFrame}) translate(-160 -196)">
      {#if step<=19}<Hob {step} {progress}/>{:else}<Serving {step} {progress}/>{/if}
    </g>
  {:else if step===21}<Serving {step} {progress}/>{/if}
</g>
