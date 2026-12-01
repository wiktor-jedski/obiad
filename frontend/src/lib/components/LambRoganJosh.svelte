<svelte:options namespace="svg" />
<script lang="ts">
  import Prep from './LambRoganJoshPrep.svelte';
  import GarlicPress from './BlackBeansHotpotPrep.svelte';
  import PeelGinger from './KidneyBeanCurryPrep.svelte';
  import GrateGinger from './TandooriChickenPrep.svelte';
  import CubeLamb from './IrishStewLamb.svelte';
  import ChopCoriander from './GrilledCornWithGarlicMayoGratedCheesePrep.svelte';
  import Hob from './LambRoganJoshHob.svelte';
  import Finish from './LambRoganJoshFinish.svelte';
  let {step,progress}:{step:number;progress:number}=$props();
</script>

<g stroke="#493a2e" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">
  {#if step===1 || step===2 || step===6}<Prep {step} {progress}/>
  {:else if step===3}<GarlicPress step={2} {progress}/>
  {:else if step===4}<PeelGinger step={1} {progress}/>
  {:else if step===5}<GrateGinger step={7} {progress}/>
  {:else if step===7}<CubeLamb step={12} {progress}/>
  {:else if step>=8 && step<=14}<Hob {step} {progress}/>
  {:else if step===15}<g class="herb-board"><ChopCoriander step={5} {progress}/></g>
  {:else if step>=16 && step<=18}<Finish {step} {progress}/>{/if}
</g>

<style>
  /* The ready-to-eat garnish goes on a separate board from the raw lamb. */
  .herb-board :global(path[fill='#a6774e']) { fill: #70948d; }
  .herb-board :global(path[fill='#dfb889']) { fill: #b6d2c8; }
  .herb-board :global(path[stroke='#be946b']),
  .herb-board :global(ellipse[fill='#a37c58']) { display: none; }
</style>