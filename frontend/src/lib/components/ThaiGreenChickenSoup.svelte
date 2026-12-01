<svelte:options namespace="svg" />
<script lang="ts">
  import Prep from './ThaiGreenChickenSoupPrep.svelte';
  import Hob from './ThaiGreenChickenSoupHob.svelte';
  import Jug from './ThaiGreenChickenSoupJug.svelte';
  import Serve from './ThaiGreenChickenSoupServe.svelte';
  import TrimAndHalveBeans from './TahiniLentilsBeans.svelte';
  let {step,progress}:{step:number;progress:number}=$props();
</script>

<g stroke="#352e29" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">
  {#if step>=1 && step<=4}<Prep {step} {progress}/>
  {:else if (step>=5 && step<=8) || step===10 || step===11 || step===14}<Hob {step} {progress}/>
  {:else if step===9}
    <g transform="translate(259 40) scale(.43) translate(-160 -110)"><Hob step={8} {progress} background/></g>
    <TrimAndHalveBeans {progress}/>
  {:else if step===12 || step===13}
    <g transform="translate(54 54) scale(.44) translate(-160 -110)"><Hob step={11} {progress} background/></g>
    <Jug {step} {progress}/>
  {:else if step===15}<Serve {progress}/>{/if}
</g>
