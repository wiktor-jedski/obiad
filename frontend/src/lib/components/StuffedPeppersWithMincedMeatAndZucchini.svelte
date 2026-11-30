<svelte:options namespace="svg" />

<script lang="ts">
  import Prep from './StuffedPeppersWithMincedMeatAndZucchiniPrep.svelte';
  import Pan from './StuffedPeppersWithMincedMeatAndZucchiniPan.svelte';
  import Tray from './StuffedPeppersWithMincedMeatAndZucchiniTray.svelte';

  let {step,progress}: {step:number;progress:number} = $props();
</script>

<g fill="none" stroke="#493c31" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
  {#if step<=3 || (step>=6 && step<=8)}
    <Prep {step} {progress} />
  {:else if step>=9 && step<=14}
    <Pan {step} {progress} />
  {:else if step===4 || step===5 || (step>=15 && step<=20)}
    <Tray {step} {progress} />
  {/if}
</g>
