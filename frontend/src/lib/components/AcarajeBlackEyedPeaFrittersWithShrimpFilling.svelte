<svelte:options namespace="svg" />
<script lang="ts">
  import Prep from './AcarajeBlackEyedPeaFrittersWithShrimpFillingPrep.svelte';
  import Mixture from './AcarajeBlackEyedPeaFrittersWithShrimpFillingMixture.svelte';
  import Pan from './AcarajeBlackEyedPeaFrittersWithShrimpFillingPan.svelte';
  import Fry from './AcarajeBlackEyedPeaFrittersWithShrimpFillingFry.svelte';
  import Serve from './AcarajeBlackEyedPeaFrittersWithShrimpFillingServe.svelte';
  let {step,progress}:{step:number;progress:number}=$props();
</script>

<g stroke="#493d32" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round">
  {#if (step>=1 && step<=4) || step===12}<Prep {step} {progress}/>
  {:else if step===5 || step===10 || step===11 || step===13 || step===14}<Mixture {step} {progress}/>
  {:else if step>=6 && step<=9}<Pan {step} {progress}/>
  {:else if step>=15 && step<=19}<Fry {step} {progress}/>
  {:else if step===20 || step===21}<Serve {step} {progress}/>{/if}
</g>
