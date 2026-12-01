<svelte:options namespace="svg" />

<script lang="ts">
  import Dough from './FlamicheDough.svelte';
  import Shell from './FlamicheShell.svelte';
  import Leeks from './FlamicheLeeks.svelte';
  import Filling from './FlamicheFilling.svelte';
  import Bake from './FlamicheBake.svelte';
  let {step,progress}:{step:number;progress:number}=$props();
</script>

<g stroke="#493e33" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
  {#if step>=1 && step<=6}<Dough {step} {progress} />
  {:else if step>=7 && step<=9 || step===16 || step===18}<Shell {step} {progress} />
  {:else if step>=10 && step<=14}<Leeks {step} {progress} />
  {:else if step>=21 && step<=23}<Filling {step} {progress} />
  {:else if step===15 || step===17 || step===19 || step===20 || step>=24 && step<=26}<Bake {step} {progress} />{/if}
</g>
