<svelte:options namespace="svg" />
<script lang="ts">
  import Rice from './BeefBanhMiBowlsWithSrirachaMayoCarrotPickledCucumberRice.svelte';
  import Prep from './BeefBanhMiBowlsWithSrirachaMayoCarrotPickledCucumberPrep.svelte';
  import Dressings from './BeefBanhMiBowlsWithSrirachaMayoCarrotPickledCucumberDressings.svelte';
  import Pan from './BeefBanhMiBowlsWithSrirachaMayoCarrotPickledCucumberPan.svelte';
  import Serve from './BeefBanhMiBowlsWithSrirachaMayoCarrotPickledCucumberServe.svelte';
  let {step,progress}:{step:number;progress:number}=$props();
</script>
<g stroke="#493e33" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">
  {#if (step>=1 && step<=4) || step===19}<Rice {step} {progress}/>
  {:else if step>=5 && step<=12}<Prep {step} {progress}/>
  {:else if step===13 || step===14}<Dressings {step} {progress}/>
  {:else if step>=15 && step<=18}<Pan {step} {progress}/>
  {:else if step>=20 && step<=23}<Serve {step} {progress}/>{/if}
</g>
