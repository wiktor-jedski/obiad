<svelte:options namespace="svg" />
<script lang="ts">
  import OnionPrep from './OnionPrep.svelte';
  import Slices from './SnertDutchSplitPeaSoupSlices.svelte';
  import Prep from './BroccoliStiltonSoupPrep.svelte';
  import Hob from './BroccoliStiltonSoupHob.svelte';
  import Finish from './BroccoliStiltonSoupFinish.svelte';
  import { board, part } from './ZucchiniKitchen.svelte';
  let {step,progress}:{step:number;progress:number}=$props();
</script>

<g stroke="#493c31" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round">
  {#if step===1}
    <OnionPrep action="dice" {progress}/>
  {:else if step===2}
    {@render board()}
    <g transform="translate(81 104) scale(1.19)"><Slices kind="celery" progress={part(progress,.02,.47)}/></g>
    <g transform="translate(100 143) scale(1.28)"><Slices kind="leek" progress={part(progress,.49,.95)}/></g>
  {:else if step===3 || step===4}
    <Prep {step} {progress}/>
  {:else if step>=5 && step<=11}
    <Hob {step} {progress}/>
  {:else if step>=12 && step<=14}
    <Finish {step} {progress}/>
  {/if}
</g>
