<svelte:options namespace="svg" />
<script lang="ts">
  import Peppercorns from './SichuanEggplantPepper.svelte';
  import Marinade from './BeefAsadoMarinade.svelte';
  import Braise from './BeefAsadoBraise.svelte';
  import Vegetables from './BeefAsadoVegetables.svelte';
  import Sauce from './BeefAsadoSauce.svelte';
  import Serve from './BeefAsadoServe.svelte';
  import { definitions } from './BeefAsadoFood.svelte';
  let {step,progress}:{step:number;progress:number}=$props();
  const id=$props.id();
</script>

<g stroke="#49392f" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
  {@render definitions(id)}
  {#if step===1}<g class="pepper"><Peppercorns {progress}/></g>
  {:else if step===2 || step===3}<Marinade {step} {progress} {id}/>
  {:else if step>=4 && step<=9}<Braise {step} {progress} {id}/>
  {:else if step>=10 && step<=14}<Vegetables {step} {progress}/>
  {:else if step>=15 && step<=20}<Sauce {step} {progress} {id}/>
  {:else if step>=21 && step<=23}<Serve {step} {progress} {id}/>
  {/if}
</g>

<style>
  /* The same mortar and coarse fracture, with dark pepper husks rather than red Sichuan husks. */
  .pepper :global([fill="#a3513f"]), .pepper :global([fill="#bd6a4d"]),
  .pepper :global([fill="#a45a3d"]), .pepper :global([fill="#bb7350"]) { fill: #584a3c; stroke: #3c332a; }
  .pepper :global([stroke="#eba879"]) { stroke: #a28c70; }
  .pepper :global([fill="#e1ab79"]) { fill: #c1a47d; }
</style>
